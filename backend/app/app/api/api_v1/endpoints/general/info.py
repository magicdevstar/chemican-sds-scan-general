import os
import re
from typing import Any, Dict, List, Optional, Union, Type

import requests
from app import schemas
from app.constant.enum import PlanId
from app.constant.regex import (NOT_FREE_DOMAIN_EMAIL, INTERNATIONAL_PHONE_NUMBER_REGEX,
                                POSITION_PATTERN)
from app.core.config import settings
from app.crud.zendesk import SubmitInquiryFormBody, submit_form
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from app.plugin.hubspot import (api_search_contact_by_email,
                                api_update_contact_properties,
                                api_update_contact_status, create_new_contact)
from app.plugin.slack import sendError, sendSlackNotification
from app.utils.create_recaptcha import create_recaptcha_assessment
from app.utils.file_validation import validate_files
from app.utils.regex import disallow_characters
from app.utils.sanatizer import escape_html
from app.utils.translator import Translator
from fastapi import APIRouter, Body, Form, HTTPException, UploadFile, BackgroundTasks
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator
from pydantic.networks import EmailStr
from app.utils.hubspot import save_utm_properties_if_first_time
import copy
from copy import deepcopy


router = APIRouter()
cloud_logger = CloudLogger()


class SendDocumentBody(BaseModel):
    first_name: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    last_name: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    department: Optional[str] = Field(..., min_length=1, pattern=disallow_characters([","]))
    position: Optional[str] = Field(..., pattern=POSITION_PATTERN)
    phone: str = Field(..., pattern=INTERNATIONAL_PHONE_NUMBER_REGEX)
    company_name: str = Field(..., min_length=1)
    email: EmailStr = Field(...)
    g_recaptcha_response: str = Field(...)
    utm_source: Optional[str] = Field(default=None)
    utm_medium: Optional[str] = Field(default=None)
    utm_campaign: Optional[str] = Field(default=None)
    utm_term: Optional[str] = Field(default=None)
    utm_content: Optional[str] = Field(default=None)

    @field_validator("first_name")
    def first_name_validator(cls, value):
        return escape_html(value)

    @field_validator("last_name")
    def last_name_validator(cls, value):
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
    def validate_company_name(cls, value):
        disallow_words = ["-", "ー", "なし", "個人"]
        if value in disallow_words:
            raise ValueError("company_name is invalid")
        return escape_html(value)

@router.post("/inquiry/document", response_model=schemas.Msg, status_code=201)
async def inquiry_document(
    body: SendDocumentBody,
    background_tasks: BackgroundTasks,
) -> Any:
    hubspot_url = "Error：詳細を確認してください"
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
        recaptcha_result = create_recaptcha_assessment(body.g_recaptcha_response, "signup")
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

            background_tasks.add_task(
                save_utm_properties_if_first_time,
                contact=contact,
                email=body.email,
                contact_id=contact_id,
                utm_values=copy.deepcopy({
                    "utm_source": utm_values.get("utm_source"),
                    "utm_medium": utm_values.get("utm_medium"),
                    "utm_campaign": utm_values.get("utm_campaign"),
                    "utm_term": utm_values.get("utm_term"),
                    "utm_content": utm_values.get("utm_content"),
                })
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
            contact_id = contact.id
            background_tasks.add_task(
                save_utm_properties_if_first_time,
                contact=contact,
                email=body.email,
                contact_id=contact_id,
                utm_values=copy.deepcopy({
                    "utm_source": utm_values.get("utm_source"),
                    "utm_medium": utm_values.get("utm_medium"),
                    "utm_campaign": utm_values.get("utm_campaign"),
                    "utm_term": utm_values.get("utm_term"),
                    "utm_content": utm_values.get("utm_content"),
                })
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
            text=Translator.t('messages.services_materials_inquiry').format(body.company_name, body.last_name + body.first_name, body.email, body.department, body.position, body.phone, hubspot_url)
        )
        file: bytes = open("app/asset/3minutes_chemican.pdf", "rb").read()
        send_email(
            toList=[body.email],
            subject=Translator.t('messages.chemican_materials_overview').format(body.last_name),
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

async def process_zendesk_request_in_background(body: dict, body_type: Type[BaseModel], subject: str, description: str, attachments: Optional[List[dict]] = None):
    try:
        body_instance = body_type(**body)

        body_with_subject = body_instance.dict()
        body_with_subject["subject"] = subject or body.get("subject", "")
        body_with_subject["description"] = description or body.get("description", "")
        body_with_subject_model = SubmitInquiryFormBody(**body_with_subject)

        # Zendesk の処理を呼び出し
        await submit_form(body_with_subject_model, attachments)
    except Exception as e:
        sendError(
            url=settings.SLACK_WEBHOOK_URL_INQUIRY,
            text=(
                f"Zendesk APIの呼び出しに失敗しました"
                + f"\n処理: {subject}(JA)"
                + f"\n企業名: {body.get('company_name', '')}"
                + f"\n問い合わせした人: {body.get('last_name', '')} {body.get('first_name', '')}"
                + f"\nエラー内容: {str(e)}"
            ),
        )
        cloud_logger.log_exception(e)


async def process_files(files: Optional[Union[UploadFile, List[UploadFile]]]) -> List[Dict[str, bytes]]:
    """
    ファイルを処理し、添付ファイルの情報リストを返す関数。

    Args:
        files (Optional[Union[UploadFile, List[UploadFile]]]): 処理対象のファイル（単一または複数）

    Returns:
        List[Dict[str, bytes]]: {"name": ファイル名, "data": ファイル内容} のリスト
    """
    # Noneの場合は空リストを設定
    files = files or []

    # 単一ファイルをリストに変換
    if not isinstance(files, list):
        files = [files]

    attachments = []
    for file in files:
        try:
            # ファイルポインタを先頭に戻す
            file.file.seek(0)

            # ファイル内容を読み取る
            file_content = await file.read()

            # 添付ファイル情報をリストに追加
            attachments.append({"data": file_content, "name": file.filename})

        except Exception as e:
            # エラーログと例外スロー
            cloud_logger.log_exception(e)
            raise ValueError(f"ファイルの読み込みに失敗しました: {file.filename}")

        finally:
            try:
                # ファイルを閉じる
                await file.close()
            except Exception as e:
                cloud_logger.log_warning(f"Warning: Failed to close file {file.filename}. Error: {e}")

    return attachments

## お問い合わせ
@router.post("/inquiry/contact", response_model=schemas.Msg, status_code=201)
async def inquiry_contact(
    background_tasks: BackgroundTasks,
    first_name: str = Form(..., min_length=1),
    last_name: str = Form(..., min_length=1),
    email: EmailStr = Form(...),
    company_name: str = Form(..., min_length=1),
    department: Optional[str] = Form(None, min_length=1),
    position: Optional[str] = Form(None),
    phone: Optional[str] = Form(..., pattern=INTERNATIONAL_PHONE_NUMBER_REGEX),
    subject: Optional[str] = Form(..., min_length=1, max_length=100),
    description: Optional[str] = Form(..., min_length=1, max_length=2000),
    files: List[UploadFile] = Form(None),
    g_recaptcha_response: str = Form(..., description="Google reCAPTCHA response"),
    utm_source: Optional[str] = Form(default=None),
    utm_medium: Optional[str] = Form(default=None),
    utm_campaign: Optional[str] = Form(default=None),
    utm_term: Optional[str] = Form(default=None),
    utm_content: Optional[str] = Form(default=None),
) -> Any:

    hubspot_url = "Error：詳細を確認してください"
    department = "なし"
    position = "なし"

    recaptcha_result = create_recaptcha_assessment(g_recaptcha_response, "signup")
    if not recaptcha_result or recaptcha_result.risk_analysis.score < 0.5:
        return JSONResponse(
            status_code=400,
            content={"message": "Invalid or failed reCAPTCHA. Please try again."},
        )

    try:
        await validate_files(files)
    except HTTPException as e:
        return JSONResponse(status_code=e.status_code, content={"error": e.detail})

    attachments = await process_files(files)

    body = SubmitInquiryFormBody(
        first_name=first_name,
        last_name=last_name,
        email=email,
        company_name=company_name,
        department=department,
        position=position,
        phone=phone,
        subject=subject,
        description=description,
    )
    # HubSpot関連処理（業務エラーにしない）
    try:
        # Zendesk 処理
        background_tasks.add_task(
            process_zendesk_request_in_background,
            copy.deepcopy(body.dict()),
            SubmitInquiryFormBody,
            subject,
            description,
            attachments,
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

            background_tasks.add_task(
                save_utm_properties_if_first_time,
                contact=contact,
                email=body.email,
                contact_id=contact_id,
                utm_values=copy.deepcopy({
                    "utm_source": utm_source,
                    "utm_medium": utm_medium,
                    "utm_campaign": utm_campaign,
                    "utm_term": utm_term,
                    "utm_content": utm_content,
                })
            )
            hubspot_url = (
                f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
            )
        else:
            contact = create_new_contact(
                mail=body.email,
                company=body.company_name,
                phone=body.phone,
                firstname=body.first_name,
                lastname=body.last_name,
                department=body.department,
                position=body.position,
                service_name="お問い合わせ",
            )
            contact_id = contact.id
            contact = await save_utm_properties_if_first_time(
                contact=contact,
                email=body.email,
                contact_id=contact_id,
                utm_values={
                    "utm_source": utm_source,
                    "utm_medium": utm_medium,
                    "utm_campaign": utm_campaign,
                    "utm_term": utm_term,
                    "utm_content": utm_content,
                }
            )

            contact_id = contact.id
            background_tasks.add_task(
                save_utm_properties_if_first_time,
                contact=contact,
                email=body.email,
                contact_id=contact_id,
                utm_values=copy.deepcopy({
                    "utm_source": utm_source,
                    "utm_medium": utm_medium,
                    "utm_campaign": utm_campaign,
                    "utm_term": utm_term,
                    "utm_content": utm_content,
                })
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
                + "\n処理: お問い合わせ"
                + f"\n企業名: {body.company_name}"
                + f"\n問い合わせした人: {body.last_name} {body.first_name}"
            ),
        )

    try:
        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_INQUIRY,
            text=f"お問い合わせがありました\n企業名: {body.company_name}\n氏名: {body.last_name + body.first_name}\nEmail: {body.email}\n部署名: {body.department}\n役職: {body.position}\n電話番号: {body.phone}\nHubspot URL: {hubspot_url}",
        )

        send_email(
            toList=[settings.EMAIL_RECIPIENTS],
            subject=f"お問い合わせ - {body.company_name}: {body.last_name} {body.first_name}様",
            files=attachments,
            mime_type="html",
            content=f"""
- Name: {body.last_name} {body.first_name}<br>
- Company: {body.company_name}<br>
- Email: {body.email}<br>
- Department: {body.department or 'なし'}<br>
- Position: {body.position or 'なし'}<br>
- Phone: {body.phone or 'なし'}<br>
- Subject: {body.subject or 'なし'}<br>
- Description: {body.description or 'なし'}<br>
    """,
)

        if files:
            attachment_message = Translator.t(
                'messages.contact_inquiry_confirmation_email_attachment'
            ).format(len(files))
        else:
            attachment_message = Translator.t(
                'messages.contact_inquiry_confirmation_email_attachment_none'
            )

        email_content = Translator.t('messages.contact_inquiry_confirmation_email_body').format(
            body.last_name,
            body.first_name,
            body.last_name,
            body.first_name,
            body.company_name,
            body.email,
            body.phone,
            body.subject,
            body.description,
            attachment_message
        )

        subject_message = Translator.t('messages.contact_inquiry_confirmation_email_subject').format(body.last_name)

        send_email(
            toList=[body.email],
            subject=subject_message,
            files=[],
            mime_type="html",
            content=email_content
        )

        res = jsonable_encoder({"message": "success"})
        return JSONResponse(content=res)

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )

##　お見積もり
@router.post("/inquiry/estimate", response_model=schemas.Msg, status_code=201)
async def inquiry_estimate(
    background_tasks: BackgroundTasks,
    first_name: str = Form(..., min_length=1),
    last_name: str = Form(..., min_length=1),
    email: EmailStr = Form(...),
    company_name: str = Form(..., min_length=1),
    department: Optional[str] = Form(None, min_length=1),
    position: Optional[str] = Form(None),
    phone: Optional[str] = Form(..., pattern=INTERNATIONAL_PHONE_NUMBER_REGEX),
    description: Optional[str] = Form(..., min_length=1, max_length=2000),
    files: List[UploadFile] = Form(None),
    g_recaptcha_response: str = Form(..., description="Google reCAPTCHA response"),
    utm_source: Optional[str] = Form(default=None),
    utm_medium: Optional[str] = Form(default=None),
    utm_campaign: Optional[str] = Form(default=None),
    utm_term: Optional[str] = Form(default=None),
    utm_content: Optional[str] = Form(default=None),
) -> Any:

    hubspot_url = "Error：詳細を確認してください"
    department = "なし"
    position = "なし"
    subject = "お見積もり"

    recaptcha_result = create_recaptcha_assessment(g_recaptcha_response, "signup")
    if not recaptcha_result or recaptcha_result.risk_analysis.score < 0.5:
        return JSONResponse(
            status_code=400,
            content={"message": "Invalid or failed reCAPTCHA. Please try again."},
        )
    try:
        await validate_files(files)
    except HTTPException as e:
        return JSONResponse(status_code=e.status_code, content={"error": e.detail})

    attachments = await process_files(files)

    body = SubmitInquiryFormBody(
        first_name=first_name,
        last_name=last_name,
        email=email,
        company_name=company_name,
        department=department,
        position=position,
        phone=phone,
        subject=subject,
        description=description,
    )
    # HubSpot関連処理（業務エラーにしない）
    try:
        # Zendesk 処理
        background_tasks.add_task(
            process_zendesk_request_in_background,
            copy.deepcopy(body.dict()),
            SubmitInquiryFormBody,
            subject,
            description,
            attachments,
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

            background_tasks.add_task(
                save_utm_properties_if_first_time,
                contact=contact,
                email=body.email,
                contact_id=contact_id,
                utm_values=copy.deepcopy({

                    "utm_source": utm_source,
                    "utm_medium": utm_medium,
                    "utm_campaign": utm_campaign,
                    "utm_term": utm_term,
                    "utm_content": utm_content,
                })
            )
            hubspot_url = (
                f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
            )
        else:
            contact = create_new_contact(
                mail=body.email,
                company=body.company_name,
                phone=body.phone,
                firstname=body.first_name,
                lastname=body.last_name,
                department=body.department,
                position=body.position,
                service_name="お見積もり",
            )
            contact_id = contact.id
            contact = await save_utm_properties_if_first_time(
                contact=contact,
                email=body.email,
                contact_id=contact_id,
                utm_values={
                    "utm_source": utm_source,
                    "utm_medium": utm_medium,
                    "utm_campaign": utm_campaign,
                    "utm_term": utm_term,
                    "utm_content": utm_content,
                }
            )

            contact_id = contact.id
            background_tasks.add_task(
                save_utm_properties_if_first_time,
                contact=contact,
                email=body.email,
                contact_id=contact_id,
                utm_values=copy.deepcopy({
                    "utm_source": utm_source,
                    "utm_medium": utm_medium,
                    "utm_campaign": utm_campaign,
                    "utm_term": utm_term,
                    "utm_content": utm_content,
                })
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
                + "\n処理: お見積もり"
                + f"\n企業名: {body.company_name}"
                + f"\n問い合わせした人: {body.last_name} {body.first_name}"
            ),
        )

    try:
        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_INQUIRY,
            text=f"お見積もり依頼がありました\n企業名: {body.company_name}\n氏名: {body.last_name + body.first_name}\nEmail: {body.email}\n部署名: {body.department}\n役職: {body.position}\n電話番号: {body.phone}\nHubspot URL: {hubspot_url}",
        )

        send_email(
            toList=[settings.EMAIL_RECIPIENTS],
            subject=f"お見積もり - {body.company_name}: {body.last_name} {body.first_name}様",
            files=attachments,
            mime_type="html",
            content=f"""
- Name: {body.last_name} {body.first_name}<br>
- Company: {body.company_name}<br>
- Email: {body.email}<br>
- Department: {body.department or 'なし'}<br>
- Position: {body.position or 'なし'}<br>
- Phone: {body.phone or 'なし'}<br>
- Subject: {body.subject or 'なし'}<br>
- Description: {body.description or 'なし'}<br>
    """,
)

        attachment_message = (
            f"- 添付ファイル: {len(files)}件を受け付けました<br>" if files else "- 添付ファイル: なし<br>"
        )

        send_email(
            toList=[body.email],
            subject=f"[ケミカン]お見積りのご依頼を承りました -  {body.last_name}様",
            files=[],
            mime_type="html",
            content=f"""
{body.last_name} {body.first_name}様
<br>
お世話になります。<br>
以下の内容でお見積りのご依頼を承りました。<br>
<br>
- お名前: {body.last_name} {body.first_name}<br>
- 会社名: {body.company_name or 'なし'}<br>
- メールアドレス: {body.email}<br>
- 電話番号: {body.phone or 'なし'}<br>
- 問い合わせ内容: {body.description or 'なし'}<br>
{attachment_message}
<br>
どうぞよろしくお願いいたします。<br>
<br>
※ 送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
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
お問い合わせ： https://chemican.com/contact<br>
===================================<br>
""",
)

        res = jsonable_encoder({"message": "success"})
        return JSONResponse(content=res)

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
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
            text=f"資料請求がありました\n企業名: {company_name}\n氏名: {last_name + first_name}\nEmail: {email}\n部署名: {department}\n役職: {position}\n電話番号: {phone}\nHubspot URL: {hubspot_url}",  # noqa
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
