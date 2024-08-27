import os
import uuid
import requests
import logging
from datetime import datetime, timedelta, timezone
from typing import Any

from app import crud, schemas
from app.api import deps
from app.background.add_dynamic_list import task_add_dynamic_list
from app.constant.enum import PlanId, RoleId
from app.constant.regex import PASSWORD_PATTERN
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
from fastapi import APIRouter, Body, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session
from google.cloud import recaptchaenterprise_v1
from google.cloud.recaptchaenterprise_v1.types import Assessment

router = APIRouter()
cloud_logger = CloudLogger()

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

RECAPTCHA_KEY = os.getenv("RECAPTCHA_SECRET_KEY")
credentials = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
PROJECT_ID = "sds-scan"

def create_assessment(project_id: str, recaptcha_key: str, token: str, recaptcha_action: str) -> Assessment:
    """Create an assessment to analyze the risk of a UI action."""
    client = recaptchaenterprise_v1.RecaptchaEnterpriseServiceClient()
    # Set the properties of the event to be tracked.
    event = recaptchaenterprise_v1.Event()
    event.site_key = recaptcha_key
    event.token = token

    assessment = recaptchaenterprise_v1.Assessment()
    assessment.event = event

    project_name = f"projects/{project_id}"

    # Build the assessment request.
    request = recaptchaenterprise_v1.CreateAssessmentRequest()
    request.assessment = assessment
    request.parent = project_name

    response = client.create_assessment(request)

    # Check if the token is valid.
    if not response.token_properties.valid:
        logging.error(
            "The CreateAssessment call failed because the token was invalid for the following reasons: %s",
            response.token_properties.invalid_reason
        )
        return None

    # Check if the expected action was executed.
    if response.token_properties.action != recaptcha_action:
        logging.error(
            "The action attribute in your reCAPTCHA tag does not match the action you are expecting to score"
        )
        return None
    else:
        # Get the risk score and the reason(s).
        for reason in response.risk_analysis.reasons:
            logging.info("Risk reason: %s", reason)
        logging.info("The reCAPTCHA score for this token is: %s", response.risk_analysis.score)

        # Return the assessment response for further processing if needed
        return response


@router.post("", response_model=schemas.company.CompanyResponse)
def create_company_with_user(
    *,
    db: Session = Depends(deps.get_db),
    first_name: str = Body(...),
    last_name: str = Body(...),
    middle_name: str = Body(...),
    department: str = Body(...),
    position: str = Body(...),
    phone: str = Body(...),
    password: str = Body(default="11AAaa!!", regex=PASSWORD_PATTERN),
    company_name: str = Body(...),
    email: EmailStr = Body(...),
    g_recaptcha_response: str = Body(...),
) -> Any:
    try:
        # Verify the reCAPTCHA response with Google reCAPTCHA Enterprise
        recaptcha_result = create_assessment(PROJECT_ID, RECAPTCHA_KEY, g_recaptcha_response, "SIGNUP_ACTION")

        logging.info("g_recaptcha_response is value: %s", recaptcha_result)

        if not recaptcha_result:
            logging.info("Invalid reCAPTCHA. Please try again.")
            return JSONResponse(
                status_code=400,
                content={"message": "Invalid reCAPTCHA. Please try again."},
            )

        # Check the reCAPTCHA score (e.g., to only proceed with scores above a certain threshold)
        if recaptcha_result.risk_analysis.score < 0.5:
            logging.info("reCAPTCHA verification failed. Please try again.")
            return JSONResponse(
                status_code=400,
                content={"message": "reCAPTCHA verification failed. Please try again."},
            )

        # logging.info("g_recaptcha_response is value: %s", g_recaptcha_response)
        # recaptcha_verification_response = requests.post(
        #     "https://www.google.com/recaptcha/api/siteverify",
        #     data={
        #         "secret": RECAPTCHA_SECRET_KEY,
        #         "response": g_recaptcha_response
        #     }
        # )
        # recaptcha_result = recaptcha_verification_response.json()
        # logging.info("Recaptcha verification response: %s", recaptcha_result)

        # if not recaptcha_result.get("success"):
        #     return JSONResponse(
        #         status_code=400,
        #         content="Invalid reCAPTCHA. Please try again.",
        #     )

        user = crud.user.get_by_email(db, email=email)
        if user:
            return JSONResponse(
                status_code=400,
                content="The user with this username already exists in the system.",
            )

        company_id = str(uuid.uuid4())
        user_id = str(uuid.uuid4())

        obj_in_company = CompanyCreate(
            uuid=company_id,
            name=company_name,
            phone=phone,
            customer_id="",
            next_paid_at=None,
            plan_id=PlanId.FREE,
            subscription_id="",
            subscribed_at=None,
            renewed_at=None,
        )
        obj_in_user = UserCreate(
            uuid=user_id,
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            email=email,
            company_id=company_id,
            password=password,
            is_active=False,
            role_id=RoleId.USER_ADMIN,
            position=position,
            phone=phone,
        )

        company = crud.company.create_with_user(
            db,
            obj_in_company=obj_in_company,
            obj_in_user=obj_in_user,
        )

        if department:
            department_id = str(uuid.uuid4())
            obj_in_department = DepartmentCreate(
                uuid=department_id,
                name=department,
                company_id=company_id,
            )
            obj_in_department_user = DepartmentUserCreate(
                department_id=department_id,
                user_id=user_id,
            )
            crud.department.create(db, obj_in=obj_in_department)
            crud.department_user.create(db, obj_in=obj_in_department_user)

        contact = api_search_contact_by_email(email)
        contact_exists = contact.total > 0

        if contact_exists:
            contact_id = contact.results[0].id
            properties = {"tenant_id": company_id}
            hs_department = contact.results[0].properties.get("busyo")
            hs_position = contact.results[0].properties.get("jobtitle")

            if hs_department is None or hs_department == "":
                properties["busyo"] = department
            if hs_position is None or hs_position == "":
                properties["jobtitle"] = position

            if properties:
                contact = api_update_contact_properties(
                    contact_id=contact_id,
                    properties=properties,
                )
            hubspot_url = f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
        else:
            service_name = "無料プラン"
            contact = create_new_contact(
                mail=email,
                company=company_name,
                phone=phone,
                firstname=first_name,
                lastname=last_name,
                department=department,
                position=position,
                service_name=service_name,
            )

            if contact is None:
                hubspot_url = "Error：詳細を確認してください"
            else:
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

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"新規ユーザーが登録されました\n企業名: {company_name}\n氏名: {last_name + first_name}\nEmail: {email}\n部署名: {department}\n役職: {position}\n電話番号: {phone}\nHubspot URL: {hubspot_url}",  # noqa
        )

        activation_token = generate_jwt_token(uuid=user_id, delta=timedelta(hours=24))
        send_email(
            toList=[email],
            subject=f"[ケミカン]アカウントの登録完了をお願いします - {last_name}様",
            mime_type="html",
            content=f"""
{last_name}様<br>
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
お問い合わせ： n-mogi.r9i@chemican.com<br>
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
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.put("/activation")
def activate_user(
    *,
    db: Session = Depends(deps.get_db),
    token: str = Body(default="", embed=True),
) -> Any:
    try:
        decrypted_token = verify_jwt_token(token)
        if not decrypted_token:
            return JSONResponse(status_code=400, content="不正なトークンです")

        uuid = decrypted_token["sub"]
        expired_at = datetime.fromtimestamp(decrypted_token["exp"], timezone.utc)
        if expired_at < datetime.now(timezone.utc):
            return JSONResponse(
                status_code=400,
                content="トークンの有効期限が切れています。再度アカウント登録完了メールを送信してください。",
            )

        user = crud.user.get_by_uuid(db, uuid=uuid)
        if not user:
            return JSONResponse(
                status_code=400,
                content="The user with this username already exists in the system.",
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
ケミカンの詳しい使い方については、<a href="https://www.canva.com/design/DAFZOAnwzW8/2N0suO5sUNr08XrC237fnA/edit?utm_content=DAFZOAnwzW8&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton">こちら</a>をご覧ください。<br>
<br>
なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。<br>
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。<br>
<br>
ケミカンについて、オンラインで詳しくご説明することも可能です。<br>
以下の日程調整ツールでご都合の良い日時を1つお選びください。<br>
<br>
（30min）<br>
https://timerex.net/s/n-mogi.r9i_465f/17d58d5a<br>
（60min）<br>
https://timerex.net/s/n-mogi.r9i_465f/21a5a557<br>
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
お問い合わせ： n-mogi.r9i@chemican.com<br>
===================================<br>
""",
        )

        db.commit()

        # 有償プランの企業へ参加した場合、HubSpotコンタクトを更新する
        if user.company.plan_id > 0:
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

        return JSONResponse(content={})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
