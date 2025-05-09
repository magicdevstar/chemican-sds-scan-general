import logging
import os
import re
import uuid
from datetime import datetime, timedelta, timezone
from typing import Any, Optional

from app import crud, schemas
from app.api import deps
from app.background.add_dynamic_list import task_add_dynamic_list
from app.constant.constant import COMPETITOR_DOMAIN_LIST
from app.constant.enum import PlanId, RoleId, UsedTokenType
from app.constant.regex import (NOT_FREE_DOMAIN_EMAIL,
                                PHONE_NUMBER_PATTERN, POSITION_PATTERN)
from app.core.config import settings
from app.core.security import generate_jwt_token, verify_jwt_token, get_password_hash
from app.core import auth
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
from app.utils.sanatizer import escape_html, escape_html_for_outlook
from fastapi import APIRouter, Depends, BackgroundTasks
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session
from app.constant.constant import DEFAULT_LOCALE
from typing import Any, Optional
import secrets
import string
from app.utils.hubspot import save_utm_properties_if_first_time
from app.utils.translator import Translator
from copy import deepcopy
from app.constant.constant import SUPPORT_LOGIN_ERROR_URL

router = APIRouter()
cloud_logger = CloudLogger()


class CreateCompanyWithUserBody(BaseModel):
    first_name: str = Field(..., min_length=1,
                            pattern=disallow_characters([","]))
    last_name: str = Field(..., min_length=1,
                           pattern=disallow_characters([","]))
    middle_name: str = Field(None, pattern=disallow_characters([","]))
    department: str = Field(..., min_length=1,
                            pattern=disallow_characters([","]))
    position: str = Field(..., pattern=POSITION_PATTERN)
    phone: str = Field(..., pattern=PHONE_NUMBER_PATTERN)
    company_name: str = Field(..., min_length=1)
    email: EmailStr = Field(...)
    g_recaptcha_response: str = Field(...)
    locale: str = Field(default=DEFAULT_LOCALE)
    utm_source: Optional[str] = Field(default=None)
    utm_medium: Optional[str] = Field(default=None)
    utm_campaign: Optional[str] = Field(default=None)
    utm_term: Optional[str] = Field(default=None)
    utm_content: Optional[str] = Field(default=None)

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

    @field_validator("email")
    def email_validator(cls, value):
        regex = re.compile(NOT_FREE_DOMAIN_EMAIL)
        if not regex.match(value):
            raise ValueError("invalid email")

        domain = value.split("@")[-1].lower()
        if domain in COMPETITOR_DOMAIN_LIST:
            raise ValueError("invalid email")
        return escape_html(value)

    @field_validator("company_name")
    def validate_company_name(cls, value):
        disallow_words = ["-", "ー", "なし", "個人"]
        if value in disallow_words:
            raise ValueError("company_name is invalid")
        return escape_html(value)


def generate_password_by_spec(length: int = 12) -> str:
    if length < 4:
        raise ValueError("Password length must be at least 4")

    special_characters = "!#$*+-:=?@^_"

    while True:
        password = ''.join(
            secrets.choice(string.ascii_letters +
                           string.digits + special_characters)
            for _ in range(length)
        )

        if (
            any(c.islower() for c in password) and
            any(c.isupper() for c in password) and
            any(c.isdigit() for c in password) and
            any(c in special_characters for c in password)
        ):
            return password


@router.post("", response_model=schemas.company.CompanyResponse)
async def create_company_with_user(
    *,
    db: Session = Depends(deps.get_db),
    body: CreateCompanyWithUserBody,
    background_tasks: BackgroundTasks,
) -> Any:
    # HubSpot関連処理（業務エラーにしない）
    data = body.dict()
    utm_values = deepcopy({
        "utm_source": data.get("utm_source"),
        "utm_medium": data.get("utm_medium"),
        "utm_campaign": data.get("utm_campaign"),
        "utm_term": data.get("utm_term"),
        "utm_content": data.get("utm_content"),
    })
    try:
        recaptcha_result = create_recaptcha_assessment(
            body.g_recaptcha_response, "signup")
        if not recaptcha_result or recaptcha_result.risk_analysis.score < 0.5:
            return JSONResponse(
                status_code=400,
                content={"message": Translator.t(
                    'messages.recaptcha_failed_error')},
            )

        validated_password = generate_password_by_spec()

        user = crud.user.get_by_email(db, email=body.email)
        if user:
            return JSONResponse(
                status_code=400,
                content=Translator.t('messages.username_already_exists'),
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
            locale=body.locale,
        )

        company = crud.company.create_with_user(
            db,
            obj_in_company=obj_in_company,
            obj_in_user=obj_in_user,
        )

        auth.create_clerk_user(user_id, company_id, body.email,
                               get_password_hash(validated_password))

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

        hubspot_url = "Error：詳細を確認してください"
        # HubSpot関連処理（業務エラーにしない）
        if settings.ENV != "e2e":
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

                    background_tasks.add_task(
                        save_utm_properties_if_first_time,
                        contact=contact,
                        email=body.email,
                        contact_id=contact_id,
                        utm_values={
                            "utm_source": utm_values.get("utm_source"),
                            "utm_medium": utm_values.get("utm_medium"),
                            "utm_campaign": utm_values.get("utm_campaign"),
                            "utm_term": utm_values.get("utm_term"),
                            "utm_content": utm_values.get("utm_content"),
                        }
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
                    contact_id = contact.id
                    background_tasks.add_task(
                        save_utm_properties_if_first_time,
                        contact=contact,
                        email=body.email,
                        contact_id=contact_id,
                        utm_values={
                            "utm_source": utm_values.get("utm_source"),
                            "utm_medium": utm_values.get("utm_medium"),
                            "utm_campaign": utm_values.get("utm_campaign"),
                            "utm_term": utm_values.get("utm_term"),
                            "utm_content": utm_values.get("utm_content"),
                        }
                    )

                    if contact is not None:
                        contact_id = contact.id
                        # tenant_idを登録
                        properties = {"tenant_id": company_id}
                        contact = api_update_contact_properties(
                            contact_id=contact_id,
                            properties=properties,
                        )

                        hs_lead_status = contact.properties.get(
                            "hs_lead_status")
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
            db=db,
            user_uuid=user_id,
            company_id=company_id,
            used_token_type=UsedTokenType.ACTIVATION.value,
            delta=timedelta(hours=24),
        )
        send_email(
            toList=[body.email],
            subject=Translator.t(
                'messages.account_registration_reminder').format(body.last_name),
            mime_type="html",
            content=Translator.t('messages.account_registration_reminder_email').format(
                last_name=body.last_name,
                origin_url=settings.ORIGIN_URL,
                token=activation_token,
                password=escape_html_for_outlook(validated_password),
                support_url=SUPPORT_LOGIN_ERROR_URL
            )
        )

        db.commit()

        # 動的リストをバックグラウンドタスク登録する
        try:
            task_add_dynamic_list(company_id=company_id)
        except Exception as e:
            CloudLogger().log_exception(e)

        res = crud.company.get_by_uuid(db, uuid=company_id)
        return res

    except Exception as e:
        CloudLogger().log_exception(e)
        db.rollback()
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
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
            return JSONResponse(status_code=400, content=Translator.t('messages.incorrect_token'))

        uuid = decrypted_token["sub"]
        expired_at = datetime.fromtimestamp(
            decrypted_token["exp"], timezone.utc)
        if expired_at < datetime.now(timezone.utc):
            return JSONResponse(
                status_code=400,
                content=Translator.t(
                    'messages.token_expired_retry_registration'),
            )

        user = crud.user.get_by_uuid(db, uuid=uuid)
        if not user:
            return JSONResponse(
                status_code=400,
                content=Translator.t('messages.username_already_exists'),
            )

        jti = decrypted_token["jti"]
        used_user_token = crud.used_user_token.get_by_id_and_user_id_and_type(
            db,
            id=jti,
            user_id=uuid,
            type=UsedTokenType.ACTIVATION.value
        )
        if not used_user_token:
            return JSONResponse(
                status_code=400,
                content=Translator.t(
                    'messages.token_expired_retry_registration'),
            )
        crud.used_user_token.delete_activation_token_by_user_id(
            db, user_id=uuid)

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
            subject=Translator.t(
                'messages.account_registration_completed').format(user.last_name),
            mime_type="html",
            content=Translator.t('messages.account_registration_completed_email').format(
                user.last_name, settings.ORIGIN_URL, user.email, settings.ORIGIN_URL),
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
            content=Translator.t('messages.bad_request'),
        )
