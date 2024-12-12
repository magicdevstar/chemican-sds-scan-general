from fastapi import APIRouter, UploadFile, HTTPException, Form
from pydantic import BaseModel, EmailStr, Field
from zenpy.lib.api_objects import Organization, Ticket
from app.libs.zendesk import get_zenpy_client
from app.crud.zendesk import create_requester, Customer, upload_files, create_ticket
from app.plugin.cloud_logger import CloudLogger
from typing import Optional, List, Union
import requests
from app.core.config import settings

router = APIRouter()
cloud_logger = CloudLogger()



@router.post("/submit-form", response_model=dict)
async def submit_form(
    first_name: str = Form(..., min_length=1),
    last_name: str = Form(..., min_length=1),
    email: EmailStr = Form(...),
    phone: Optional[str] = Form(None),
    company_name: Optional[str] = Form(None),
    subject: str = Form(..., min_length=1),
    description: str = Form(..., min_length=1),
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
            name=f"{first_name} {last_name}",
            email=email,
            phone=phone,
            company_name=company_name,
        )

        # 顧客を検索または作成
        user = create_requester(customer)

        # ファイルアップロード
        file_ids = upload_files(files)


        # チケットを作成
        ticket_data = create_ticket(
            name=f"{first_name} {last_name}",
            email=email,
            subject=subject,
            description=description,
            phone=phone,
            priority="normal",
            file_uploads=file_ids,
            requester_id=user.id,
            company_name=company_name,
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