from fastapi import APIRouter, UploadFile, HTTPException, Form
from pydantic import BaseModel, EmailStr, Field, field_validator
from app.crud.zendesk import create_requester, Customer, upload_files, create_ticket
from app.plugin.cloud_logger import CloudLogger
from typing import Optional, List, Union
from app.constant.regex import (NOT_FREE_DOMAIN_EMAIL, PHONE_NUMBER_PATTERN, POSITION_PATTERN)
from app.utils.regex import disallow_characters
from app.utils.sanatizer import escape_html
import re

router = APIRouter()
cloud_logger = CloudLogger()


class SubmitInquiryFormBody(BaseModel):
    first_name: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    last_name: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    email: EmailStr = Field(...)
    company_name: str = Field(..., min_length=1)
    department: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    position: str = Field(..., pattern=POSITION_PATTERN)
    phone: Optional[str] = Field(None, pattern=PHONE_NUMBER_PATTERN)
    subject: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, min_length=1, max_length=2000)

    @field_validator("first_name")
    def first_name_validator(cls, value):
        return escape_html(value)

    @field_validator("last_name")
    def last_name_validator(cls, value):
        return escape_html(value)

    @field_validator("email")
    def email_validator(cls, value):
        regex = re.compile(NOT_FREE_DOMAIN_EMAIL)
        if not regex.match(value):
            raise ValueError("invalid email")
        return escape_html(value)

    @field_validator("department")
    def department_validator(cls, value):
        return escape_html(value)

    @field_validator("position")
    def position_validator(cls, value):
        return escape_html(value)

    @field_validator("company_name")
    def company_name_validator(cls, value):
        disallow_words = ["-", "ー", "なし", "個人"]
        if value in disallow_words:
            raise ValueError("company_name is invalid")
        return escape_html(value)

    @field_validator("phone")
    def phone_validator(cls, value):
        return escape_html(value)

@router.post("/submit-form", response_model=dict)
async def submit_form(
    form_data: SubmitInquiryFormBody,
    files: Optional[Union[UploadFile, List[UploadFile]]] = None,
):
    """
    Zendeskフォームの処理エンドポイント
    """
    try:
        # `files` をリスト形式に統一
        if files and not isinstance(files, list):
            files = [files]

        # 顧客情報を作成
        customer = Customer(
            name=f"{form_data.first_name} {form_data.last_name}",
            email=form_data.email,
            phone=form_data.phone,
            company_name=form_data.company_name,
        )

        # 顧客を検索または作成
        user = create_requester(customer)

        # ファイルアップロード
        file_ids = upload_files(files)


        # チケットを作成
        ticket_data = create_ticket(
            name=f"{form_data.first_name} {form_data.last_name}",
            email=form_data.email,
            subject=form_data.subject,
            description=form_data.description,
            phone=form_data.phone,
            department=form_data.department,
            position=form_data.position,
            priority="normal",
            file_uploads=file_ids,
            requester_id=user.id,
            company_name=form_data.company_name,
        )

        return {
            "status": "success",
            "ticket_id": ticket_data["ticket_id"],
            "message": ticket_data["message"],
        }

    except Exception as e:
        # 予期しないエラーのログ
        print(f"Unexpected error: {str(e)}")
        cloud_logger.log_exception(e)
        raise HTTPException(status_code=500, detail=f"予期しないエラーが発生しました: {str(e)}")