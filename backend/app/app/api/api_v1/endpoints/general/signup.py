import logging
import os
import re
import uuid
from datetime import datetime, timedelta, timezone
from typing import Any

from app import crud, schemas
from app.api import deps
from app.background.add_dynamic_list import task_add_dynamic_list
from app.constant.enum import PlanId, RoleId
from app.constant.regex import (NOT_FREE_DOMAIN_EMAIL, PASSWORD_PATTERN,
                                PHONE_NUMBER_PATTERN, POSITION_PATTERN)
from app.core.config import settings
from app.core.security import generate_jwt_token, verify_jwt_token
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from app.plugin.hubspot import (api_search_contact_by_email,
                                api_update_contact_properties,
                                api_update_contact_status, create_new_contact,
                                update_contact_due_to_plan_change)
from app.plugin.slack import sendError, sendSlackNotification
from app.schemas import DepartmentCreate, DepartmentUserCreate
from app.schemas.company import CompanyCreate
from app.schemas.user import UserCreate, UserUpdate
from app.utils.create_recaptcha import create_recaptcha_assessment
from app.utils.regex import disallow_characters
from app.utils.sanatizer import escape_html
from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session
from app.crud.zendesk import submit_form, SubmitInquiryFormBody

router = APIRouter()
cloud_logger = CloudLogger()


class CreateCompanyWithUserBody(BaseModel):
    first_name: str = Field(..., min_length=1,
                            pattern=disallow_characters([","]))
    last_name: str = Field(..., min_length=1,
                           pattern=disallow_characters([","]))
    middle_name: str = Field(..., pattern=disallow_characters([","]))
    department: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    position: str = Field(..., pattern=POSITION_PATTERN)
    phone: str = Field(..., pattern=PHONE_NUMBER_PATTERN)
    company_name: str = Field(..., min_length=1)
    email: EmailStr = Field(...)
    g_recaptcha_response: str = Field(...)
    password: str = Field(...)

    @field_validator('first_name')
    def first_name_validator(cls, value):
        return escape_html(value)

    @field_validator('last_name')
    def last_name_validator(cls, value):
        return escape_html(value)

    @field_validator('middle_name')
    def middle_name_validator(cls, value):
        return escape_html(value)

    @field_validator('department')
    def department_validator(cls, value):
        return escape_html(value)

    @field_validator('position')
    def position_validator(cls, value):
        return escape_html(value)

    @field_validator('phone')
    def phone_validator(cls, value):
        return escape_html(value)

    @field_validator('password')
    def password_complexity(cls, v):
        if not (
            any(c.islower() for c in v) and  # at least one lowercase letter
            any(c.isupper() for c in v) and  # at least one uppercase letter
            any(c.isdigit() for c in v) and   # at least one digit
            # at least one special character
            any(c in '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~' for c in v)
        ):
            raise ValueError(
                'Password must contain at least one lowercase letter, one uppercase letter, one digit, and one special character.')
        return v

    @field_validator("email")
    def email_validator(cls, value):
        regex = re.compile(NOT_FREE_DOMAIN_EMAIL)
        if not regex.match(value):
            raise ValueError("invalid email")
        return escape_html(value)

    @field_validator("company_name")
    def validate_company_name(cls, value):
        disallow_words = ["-", "ー", "なし", "個人"]
        if value in disallow_words:
            raise ValueError("company_name is invalid")
        return escape_html(value)


@router.post("", response_model=schemas.company.CompanyResponse)
async def create_company_with_user(
    *,
    db: Session = Depends(deps.get_db),
    body: CreateCompanyWithUserBody,
) -> Any:
    # HubSpot関連処理（業務エラーにしない）
    try:
        recaptcha_result = create_recaptcha_assessment(
            body.g_recaptcha_response, "signup")
        if not recaptcha_result or recaptcha_result.risk_analysis.score < 0.5:
            return JSONResponse(
                status_code=400,
                content={
                    "message": "Invalid or failed reCAPTCHA. Please try again."},
            )

        validated_password = body.password
        user = crud.user.get_by_email(db, email=body.email)
        if user:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )

        company_id = str(uuid.uuid4())
        user_id = str(uuid.uuid4())

        obj_in_company = CompanyCreate(
            uuid=company_id,
            name=body.company_name,
            phone=body.phone,
            customer_id="",
            next_paid_at=None,
            plan_id=PlanId.FREE,
            subscription_id="",
            subscribed_at=None,
            renewed_at=None,
        )
        obj_in_user = UserCreate(
            uuid=user_id,
            first_name=body.first_name,
            last_name=body.last_name,
            middle_name=body.middle_name,
            email=body.email,
            company_id=company_id,
            password=validated_password,
            is_active=False,
            role_id=RoleId.USER_ADMIN,
            position=body.position,
            phone=body.phone,
        )

        company = crud.company.create_with_user(
            db,
            obj_in_company=obj_in_company,
            obj_in_user=obj_in_user,
        )

        department_id = str(uuid.uuid4())
        obj_in_department = DepartmentCreate(
            uuid=department_id,
            name=body.department,
            company_id=company_id,
        )
        obj_in_department_user = DepartmentUserCreate(
            department_id=department_id,
            user_id=user_id,
        )
        crud.department.create(db, obj_in=obj_in_department)
        crud.department_user.create(db, obj_in=obj_in_department_user)

        # Zendesk 処理
        try:
            # `subject` に "無料トライアル" を追加
            body_with_subject = body.dict()
            body_with_subject["subject"] = "無料トライアル"
            body_with_subject["description"] = "無料トライアル"
            body_with_subject_model = SubmitInquiryFormBody(**body_with_subject)
            await submit_form(body_with_subject_model)
        except Exception as e:
            # Zendesk 処理の失敗をSlackに通知
            sendError(
                url=settings.SLACK_WEBHOOK_URL_INQUIRY,
                text=(
                    f"Zendesk APIの呼び出しに失敗しました"
                    + f"\n処理: 無料トライアル"
                    + f"\n企業名: {body.company_name}"
                    + f"\n問い合わせした人: {body.last_name} {body.first_name}"
                    + f"\nエラー内容: {str(e)}"
                ),
            )
            cloud_logger.log_exception(e)

        hubspot_url = "Error：詳細を確認してください"
        # HubSpot関連処理（業務エラーにしない）
        try:
            contact = api_search_contact_by_email(body.email)
            contact_exists = contact.total > 0

            if contact_exists:
                contact_id = contact.results[0].id
                properties = {"tenant_id": company_id}
                hs_department = contact.results[0].properties.get("busyo")
                hs_position = contact.results[0].properties.get("jobtitle")

                if hs_department is None or hs_department == "":
                    properties["busyo"] = body.department
                if hs_position is None or hs_position == "":
                    properties["jobtitle"] = body.position

                if properties:
                    contact = api_update_contact_properties(
                        contact_id=contact_id,
                        properties=properties,
                    )
                hubspot_url = f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
            else:
                service_name = "無料プラン"
                contact = create_new_contact(
                    mail=body.email,
                    company=body.company_name,
                    phone=body.phone,
                    firstname=body.first_name,
                    lastname=body.last_name,
                    department=body.department,
                    position=body.position,
                    service_name=service_name,
                )

                if contact is not None:
                    contact_id = contact.id
                    # tenant_idを登録
                    properties = {"tenant_id": company_id}
                    contact = api_update_contact_properties(
                        contact_id=contact_id,
                        properties=properties,
                    )

                    hs_lead_status = contact.properties.get("hs_lead_status")
                    # hs_lead_statusがNoneの場合のみステータスをNEWに変更する
                    if hs_lead_status is None:
                        contact = api_update_contact_status(
                            contact_id=contact_id, status="NEW"
                        )
                    hubspot_url = f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
        except:
            sendError(
                url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
                text=(
                    f"HubSpot APIの呼び出しに失敗しました"
                    + "\n処理: 新規ユーザー登録"
                    + f"\n企業名: {body.company_name}"
                    + f"\n企業ID: {company_id}"
                    + f"\nユーザーID: {user_id}"
                ),
            )
        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"新規ユーザーが登録されました\n企業名: {body.company_name}\n氏名: {body.last_name + body.first_name}\nEmail: {body.email}\n部署名: {body.department}\n役職: {body.position}\n電話番号: {body.phone}\nHubspot URL: {hubspot_url}",  # noqa
        )

        activation_token = generate_jwt_token(
            uuid=user_id, delta=timedelta(hours=24))
        send_email(
            toList=[body.email],
            subject=f"[ケミカン]アカウントの登録完了をお願いします - {body.last_name}様",
            mime_type="html",
            content=f"""
{body.last_name}様<br>
<br>
お世話になります。<br>
この度はケミカンにご登録いただきありがとうございます。<br>
以下のURLをクリックして、登録の完了をお願いいたします。<br>
<br>
{settings.ORIGIN_URL}/#/signup/activation?token={activation_token}<br>
<br>
URLの有効期限は24時間です。<br>
<br>
※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
<br>
ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
<br>
===================================<br>
株式会社ケミカン<br>
〒104-0045<br>
東京都中央区築地 3-7-1<br>
<br>
会社ウェブサイト： https://chemican.com/corporate<br>
ケミカンウェブサイト： https://chemican.com<br>
お問い合わせ： https://support.chemican.com/hc/ja/requests/new<br>
===================================<br>
""",
        )

        db.commit()

        # 動的リストをバックグラウンドタスク登録する
        task_add_dynamic_list(company_id=company_id)

        res = crud.company.get_by_uuid(db, uuid=company_id)
        return res

    except Exception as e:
        db.rollback()
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


class ActiveUserBody(BaseModel):
    token: str = Field(...)


@router.put("/activation")
def activate_user(
    *,
    db: Session = Depends(deps.get_db),
    body: ActiveUserBody,
) -> Any:
    try:
        decrypted_token = verify_jwt_token(body.token)
        if not decrypted_token:
            return JSONResponse(status_code=400, content="不正なトークンです")

        uuid = decrypted_token["sub"]
        expired_at = datetime.fromtimestamp(
            decrypted_token["exp"], timezone.utc)
        if expired_at < datetime.now(timezone.utc):
            return JSONResponse(
                status_code=400,
                content="トークンの有効期限が切れています。再度アカウント登録完了メールを送信してください。",
            )

        user = crud.user.get_by_uuid(db, uuid=uuid)
        if not user:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )

        obj_in_user = UserUpdate(
            uuid=user.uuid,
            first_name=user.first_name,
            last_name=user.last_name,
            middle_name=user.middle_name,
            email=user.email,
            company_id=user.company_id,
            is_active=True,
            role_id=user.role_id,
            position=user.position,
            phone=user.phone,
            is_subscribe=user.is_subscribe,
            tfa_phone_number=user.tfa_phone_number,
        )
        user = crud.user.update(db, db_obj=user, obj_in=obj_in_user)

        send_email(
            toList=[user.email],
            subject=f"[ケミカン] 登録が完了しました - {user.last_name}様",
            mime_type="html",
            content=f"""
{user.last_name}様<br>
<br>
お世話になります。<br>
ケミカンのご登録が完了いたしました。<br>
SDSは10件までなら無料でデータ化できます。<br>
ログインして、ぜひSDSをスキャンしてみてください。<br>
<br>
——<br>
ログイン画面はこちらです。<br>
{settings.ORIGIN_URL}/#/login<br>
<br>
ログインメールアドレスはこちらです。<br>
{user.email}<br>
<br>
ログインパスワードは、お客様が設定されたパスワードまたは招待メールに記載されております。<br>
——<br>
<br>
<br>
<br>
<br>
<br>
SDSのデータ化は簡単２ステップです。<br>
1. {settings.ORIGIN_URL}/#/login にログイン<br>
2. データ化したいSDSをアップロード（無料プランは上限10件）<br>
<br>
ケミカンの詳しい使い方については、以下のリンクをご参照ください。<br>
https://support.chemican.com/hc/ja<br>
<br>
なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。<br>
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。<br>
<br>
ケミカンについて、オンラインで詳しくご説明することも可能です。<br>
以下の日程調整ツールでご都合の良い日時を1つお選びください。<br>
<br>
https://timerex.net/s/t-shimizu_3545_314c/20de3168<br>
<br>
どうぞよろしくお願いいたします。<br>
<br>
※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
<br>
ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
<br>
===================================<br>
株式会社ケミカン<br>
〒104-0045<br>
東京都中央区築地 3-7-1<br>
<br>
会社ウェブサイト： https://chemican.com/corporate<br>
ケミカンウェブサイト： https://chemican.com<br>
お問い合わせ： https://support.chemican.com/hc/ja/requests/new<br>
===================================<br>
""",
        )

        db.commit()

        # 有償プランの企業へ参加した場合、HubSpotコンタクトを更新する
        if user.company.plan_id > 0:
            try:
                contact = api_search_contact_by_email(user.email)
                contact_exists = contact.total > 0

                result = None
                if contact_exists:
                    contact_id = contact.results[0].id
                    result = update_contact_due_to_plan_change(
                        contact_id, user.company_id, "customer"
                    )
                if not contact_exists or result is None:
                    sendError(
                        url=settings.SLACK_WEBHOOK_URL_PLAN,
                        text=(
                            f"HubSpotコンタクトの更新に失敗しました"
                            + f"\n企業名: {user.company.name}"
                            + f"\nUUID: {user.company.uuid}"
                            + f"\nユーザーID: {user.uuid}"
                            + f"\nメールアドレス: {user.email}"
                        ),
                    )
            except:
                sendError(
                    url=settings.SLACK_WEBHOOK_URL_PLAN,
                    text=(
                        f"HubSpot APIの呼び出しに失敗しました"
                        + "\n処理: 招待ユーザーのアクティベーション"
                        + f"\n企業名: {user.company.name}"
                        + f"\n企業ID: {user.company.uuid}"
                        + f"\nユーザーID: {user.uuid}"
                    ),
                )

        return JSONResponse(content={})

    except Exception as e:
        db.rollback()
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
