from app.libs.zendesk import get_zenpy_client
from fastapi import HTTPException, UploadFile, Form
import requests
from typing import Optional, List, Union
from app.core.config import settings
from zenpy.lib.exception import APIException
from zenpy.lib.api_objects import Ticket, Organization, User, Comment
from pydantic import BaseModel, EmailStr, Field, field_validator
from app.plugin.cloud_logger import CloudLogger
from app.utils.regex import disallow_characters
from app.constant.regex import (NOT_FREE_DOMAIN_EMAIL, PHONE_NUMBER_PATTERN, POSITION_PATTERN)
from app.utils.sanatizer import escape_html
import re


zenpy_client = get_zenpy_client()
cloud_logger = CloudLogger()


class SubmitInquiryFormBody(BaseModel):
    first_name: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    last_name: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    email: EmailStr = Field(...)
    company_name: str = Field(None, min_length=1)
    department: str = Field(None, min_length=1, pattern=disallow_characters([","]))
    position: str = Field(None, pattern=POSITION_PATTERN)
    phone: Optional[str] = Field(None, pattern=PHONE_NUMBER_PATTERN)
    subject: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, min_length=1, max_length=2000)

    @field_validator("first_name")
    def first_name_validator(cls, value):
        if value is not None:
            return escape_html(value)
        return value

    @field_validator("last_name")
    def last_name_validator(cls, value):
        if value is not None:
            return escape_html(value)
        return value

    @field_validator("email")
    def email_validator(cls, value):
        if value is not None:
            regex = re.compile(NOT_FREE_DOMAIN_EMAIL)
            if not regex.match(value):
                raise ValueError("invalid email")
            return escape_html(value)
        return value

    @field_validator("department")
    def department_validator(cls, value):
        if value is not None:
            return escape_html(value)
        return value

    @field_validator("position")
    def position_validator(cls, value):
        if value is not None:
            return escape_html(value)
        return value

    @field_validator("company_name")
    def company_name_validator(cls, value):
        if value is not None:
            disallow_words = ["-", "ー", "なし", "個人"]
            if value in disallow_words:
                raise ValueError("company_name is invalid")
            return escape_html(value)
        return value

    @field_validator("phone")
    def phone_validator(cls, value):
        if value is not None:
            return escape_html(value)
        return value

class Customer:
    def __init__(self, name: str, email: str, phone: Optional[str] = None, company_name: Optional[str] = None):
        if not email:
            raise ValueError("Email is required for a Customer.")
        self.name = name
        self.email = email
        self.phone = phone
        self.company_name = company_name
        self.organization_id = None

def create_requester(customer: Customer) -> User:
    """
    顧客（Customer）を検索または作成する処理。
    必要に応じて、組織も検索・作成する。
    """

    try:
        print(f"Searching for user with email: {customer.email}")

        # ユーザーを検索 (email が最も重要)
        users = zenpy_client.search(type="user", email=customer.email)
        user = next(iter(users), None)

        if user:
            print(f"User found: {user.id} (Name: {user.name})")

            # 既存ユーザーが見つかった場合、そのまま返す
            return user

        # ユーザーが見つからなければ組織の処理を開始
        organization_id = None
        if customer.company_name:
            # 組織を検索または作成
            print(f"Searching for organization with name: {customer.company_name}")

            organizations = zenpy_client.search(type="organization", name=customer.company_name)
            organization = next(iter(organizations), None)
            if not organization:
                # 組織が見つからない場合は新規作成
                print(f"No organization found, creating new one: {customer.company_name}")
                organization_data = Organization(name=customer.company_name)
                organization = zenpy_client.organizations.create(organization_data)
            organization_id = organization.id

        # 新規ユーザーを作成
        print(f"Creating new user for email: {customer.email}")

        user_data = {
            "name": customer.name,
            "email": customer.email,
        }
        if customer.phone:
            user_data["phone"] = customer.phone
        if organization_id:
            user_data["organization_id"] = organization_id

        user_object = User(**user_data)

        return zenpy_client.users.create(user_object)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"リクエスタの作成中にエラーが発生しました: {str(e)}",
        )

def upload_files(files: Optional[List[dict]]) -> List[str]:
    """Zendeskにファイルをアップロードし、トークンを返す"""
    if not files:
        print("No files to upload.")
        return []

    file_ids = []

    for file in files:
        try:
            # 辞書形式からデータを取得
            file_name = file["name"]
            file_data = file["data"]

            print(f"Uploading file: {file_name}")

            # ファイルアップロード用のリクエストを直接送信
            url = f"https://{settings.ZENDESK_SUBDOMAIN}.zendesk.com/api/v2/uploads.json?filename={file_name}"
            auth = (f"{settings.ZENDESK_EMAIL}/token", settings.ZENDESK_API_TOKEN)

            response = requests.post(
                url,
                auth=auth,  # Basic 認証形式
                files={"file": (file_name, file_data)},
            )

            if response.status_code == 201:
                upload_token = response.json()["upload"]["token"]
                file_ids.append(upload_token)
                print(f"File uploaded successfully: {file_name}, Token: {upload_token}")
            else:
                print(f"Failed to upload file {file_name}: {response.text}")
                raise HTTPException(
                    status_code=response.status_code,
                    detail=f"ファイル {file_name} のアップロードに失敗しました: {response.text}",
                )

        except requests.RequestException as e:
            print(f"Error during file upload for {file_name}: {str(e)}")
            raise HTTPException(status_code=500, detail=f"ファイルアップロード中にエラーが発生しました: {str(e)}")

    print(f"All files uploaded successfully. Tokens: {file_ids}")
    return file_ids


def create_ticket(
    name: str,
    email: str,
    subject: str,
    description: str,
    phone: Optional[str] = None,
    department: Optional[str] = None,
    position: Optional[str] = None,
    priority: str = "normal",
    file_uploads: Optional[List[str]] = None,
    requester_id: Optional[int] = None,
    company_name: Optional[str] = None,
) -> dict:
    """Zendeskチケットを作成"""

    try:
        # チケットデータの作成
        ticket = Ticket(
            subject=subject,
            description=description,
            priority=priority,
        )
        # リクエスタを設定
        if requester_id:
            ticket.requester_id = requester_id

        # full_descriptionにすべての情報を集約
        comment_body = (
            f"Name: {name}\n"
            f"Email: {email}\n"
            f"Company Name: {company_name or 'なし'}\n"
            + (f"Phone: {phone}\n" if phone else "")
            + (f"Department: {department}\n" if department else "")
            + (f"Position: {position}\n" if position else "")
            + f"Description: {description}\n"
        )

        comment = Comment(
            body=comment_body,
            public=False
        )

        # ファイルアップロードトークンを設定
        if file_uploads:
            comment.uploads = file_uploads

        # コメントをチケットに追加
        ticket.comment = comment

        # チケットを作成
        ticket_audit = zenpy_client.tickets.create(ticket)
        print(f"TicketAudit object: {ticket_audit}")

        # TicketAudit から Ticket オブジェクトを取得
        created_ticket = ticket_audit.ticket
        if not created_ticket:
            raise HTTPException(
                status_code=500,
                detail="チケットの作成は成功しましたが、チケットIDを取得できませんでした。"
            )
        print(f"Ticket created successfully: {created_ticket}")

        return {
            "ticket_id": created_ticket.id,
            "message": "Zendeskチケットが正常に作成されました",
        }

    except APIException as e:
        raise HTTPException(
            status_code=500,
            detail=f"Zendesk API エラー: {e.response.json() if e.response else str(e)}",
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"チケット作成に失敗しました: {str(e)}")

async def submit_form(
    form_data: SubmitInquiryFormBody,
    attachments: List[dict],  # すでにロード済みのファイル内容
):
    """
    Zendeskフォームの処理エンドポイント
    """
    try:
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
        file_ids = upload_files(attachments) if attachments else []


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