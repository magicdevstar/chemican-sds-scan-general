import os
import re
from typing import Any

import requests
from app import schemas
from app.constant.enum import PlanId
from app.constant.regex import (NOT_FREE_DOMAIN_EMAIL, PHONE_NUMBER_PATTERN,
                                POSITION_PATTERN)
from app.core.config import settings
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from app.plugin.hubspot import (api_search_contact_by_email,
                                api_update_contact_properties,
                                api_update_contact_status, create_new_contact)
from app.plugin.slack import sendError, sendSlackNotification
from app.utils.create_recaptcha import create_recaptcha_assessment
from app.utils.regex import disallow_characters
from fastapi import APIRouter, Body
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator
from pydantic.networks import EmailStr


from app.utils.translator import Translator
from app.utils.sanatizer import escape_html


router = APIRouter()
cloud_logger = CloudLogger()


class SendDocumentBody(BaseModel):
    first_name: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    last_name: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    middle_name: str = Field(..., pattern=disallow_characters([","]))
    department: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    position: str = Field(..., pattern=POSITION_PATTERN)
    phone: str = Field(..., pattern=PHONE_NUMBER_PATTERN)
    company_name: str = Field(..., min_length=1)
    email: EmailStr = Field(...)
    g_recaptcha_response: str = Field(...)

    @field_validator("first_name")
    def first_name_validator(cls, value):
        return escape_html(value)

    @field_validator("last_name")
    def last_name_validator(cls, value):
        return escape_html(value)

    @field_validator("middle_name")
    def middle_name_validator(cls, value):
        return escape_html(value)

    @field_validator("department")
    def department_validator(cls, value):
        return escape_html(value)

    @field_validator("position")
    def position_validator(cls, value):
        return escape_html(value)

    @field_validator("phone")
    def phone_validator(cls, value):
        return escape_html(value)

    @field_validator("email")
    def email_validator(cls, value):
        regex = re.compile(NOT_FREE_DOMAIN_EMAIL)
        if not regex.match(value):
            raise ValueError("invalid email")
        return escape_html(value)

    @field_validator("company_name")
    def company_name_validator(cls, value):
        disallow_words = ["-", "ー", "なし", "個人"]
        if value in disallow_words:
            raise ValueError("company_name is invalid")
        return escape_html(value)

@router.post("/inquiry", response_model=schemas.Msg, status_code=201)
def send_document(
    body: SendDocumentBody,
) -> Any:
    hubspot_url = "Error：詳細を確認してください"
    # HubSpot関連処理（業務エラーにしない）
    try:
        recaptcha_result = create_recaptcha_assessment(body.g_recaptcha_response, "download")
        if not recaptcha_result or recaptcha_result.risk_analysis.score < 0.5:
            return JSONResponse(
                status_code=400,
                content={"message": Translator.t('messages.recaptcha_failed_error')},
            )

        contact = api_search_contact_by_email(body.email)
        contact_exists = contact.total > 0

        if contact_exists:
            contact_id = contact.results[0].id

            properties = {}
            hs_department = contact.results[0].properties.get("busyo")
            hs_position = contact.results[0].properties.get("jobtitle")

            if hs_department is None or hs_department == "":
                properties["busyo"] = body.department
            if hs_position is None or hs_position == "":
                properties["jobtitle"] = body.position
            if properties:
                contact = api_update_contact_properties(
                    contact_id=contact_id,
                    properties=properties
                )
            hubspot_url = (
                f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
            )
        else:
            service_name = "資料請求"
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
                hs_lead_status = contact.properties.get("hs_lead_status")
                # hs_lead_statusがNoneの場合のみステータスをPAPERに変更する
                if hs_lead_status is None:
                    contact = api_update_contact_status(
                        contact_id=contact_id, status="PAPER"
                    )
                hubspot_url = (
                    f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
                )
    except:
        sendError(
            url=settings.SLACK_WEBHOOK_URL_INQUIRY,
            text=Translator.t('messages.hubspot_api_call_failed').format(body.company_name, body.last_name, body.first_name)
        )

    try:
        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_INQUIRY,
            text=Translator.t('messages.service_inquiry_received').format(body.company_name, body.last_name + body.first_name, body.email, body.department, body.position, body.phone, hubspot_url)
        )
        file: bytes = open("app/asset/3minutes_chemican.pdf", "rb").read()
        send_email(
            toList=[body.email],
            subject=Translator.t('messages.chemican_materials_overview'),
            files=[{"data": file, "name": "3minutes_chemican.pdf"}],
            mime_type="html",
            content=Translator.t('messages.chemican_overview_materials_email').format(body.last_name, settings.ORIGIN_URL, body.email)
        )

        res = jsonable_encoder({"message": Translator.t('messages.success_message')})
        return JSONResponse(content=res)

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
        )


## TODO 利用箇所がないため削除する
@router.post("/en/inquiry", response_model=schemas.Msg, status_code=201)
def en_send_document(
    first_name: str = Body(...),
    last_name: str = Body(...),
    middle_name: str = Body(...),
    department: str = Body(...),
    position: str = Body(...),
    phone: str = Body(...),
    company_name: str = Body(...),
    email: EmailStr = Body(...),
    g_recaptcha_response: str = Body(...),
) -> Any:
    """
    Form:
        user_name(str): お問い合わせした人の名前
        company_name(str): お問い合わせした企業の名前
        email(str): お問い合わせした人のemailアドレス
        phone(str): お問い合わせした人の電話番号

    Returns: メール送信の結果
    """

    hubspot_url = "Error：詳細を確認してください"
    # HubSpot関連処理（業務エラーにしない）
    try:
        recaptcha_result = create_recaptcha_assessment(g_recaptcha_response, "download")
        if not recaptcha_result or recaptcha_result.risk_analysis.score < 0.5:
            return JSONResponse(
                status_code=400,
                content={"message": Translator.t('messages.recaptcha_failed_error')},
            )

        contact = api_search_contact_by_email(email)
        contact_exists = contact.total > 0

        if contact_exists:
            contact_id = contact.results[0].id
            properties = {}
            hs_department = contact.results[0].properties.get("busyo")
            hs_position = contact.results[0].properties.get("jobtitle")
            if hs_department is None or hs_department == "":
                properties["busyo"] = department
            if hs_position is None or hs_position == "":
                properties["jobtitle"] = position
            if properties:
                contact = api_update_contact_properties(
                    contact_id=contact_id,
                    properties=properties
                )
            hubspot_url = (
                f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
            )
        else:
            service_name = "資料請求"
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

            if contact is not None:
                contact_id = contact.id
                hs_lead_status = contact.properties.get("hs_lead_status")
                # hs_lead_statusがNoneの場合のみステータスをPAPERに変更する
                if hs_lead_status is None:
                    contact = api_update_contact_status(
                        contact_id=contact_id, status="PAPER"
                    )
                hubspot_url = (
                    f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
                )
    except:
        sendError(
            url=settings.SLACK_WEBHOOK_URL_INQUIRY,
            text=(
                f"HubSpot APIの呼び出しに失敗しました"
                + "\n処理: 資料請求(EN)"
                + f"\n企業名: {company_name}"
                + f"\n問い合わせした人: {first_name} {last_name}"
            ),
        )

    try:
        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_INQUIRY,
            text=f"サービス資料の問い合わせがありました\n企業名: {company_name}\n氏名: {last_name + first_name}\nEmail: {email}\n部署名: {department}\n役職: {position}\n電話番号: {phone}\nHubspot URL: {hubspot_url}",  # noqa
        )
        send_email(
            toList=[email],
            subject=Translator.t('messages.chemican_inquiry_response'),
            files=[],
            mime_type="html",
            content=Translator.t('messages.chemican_inquiry_followup_email').format(first_name)
        )

        res = jsonable_encoder({"message": Translator.t('messages.success_message')})
        return JSONResponse(content=res)

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
        )
