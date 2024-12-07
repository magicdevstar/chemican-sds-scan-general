from fastapi import APIRouter, UploadFile, HTTPException
from pydantic import BaseModel, EmailStr, Field
from app.libs.zendesk import get_zenpy_client
from app.plugin.cloud_logger import CloudLogger
from typing import Optional, List
import requests
from app.core.config import settings

router = APIRouter()
cloud_logger = CloudLogger()

# 入力スキーマ
class ZendeskSubmitFormRequest(BaseModel):
    first_name: str = Field(..., min_length=1, example="山田")
    last_name: str = Field(..., min_length=1, example="太郎")
    email: EmailStr = Field(..., example="yamadataro@chemican.com")
    company_name: Optional[str] = Field(None, example="株式会社ケミカン")
    subject: str = Field(..., min_length=1, example="選択してください")
    description: str = Field(..., min_length=1, example="お問い合わせ内容を入力してください")

@router.post("/submit-form", response_model=dict)
async def submit_form(
    form: ZendeskSubmitFormRequest,
    files: Optional[List[UploadFile]] = None
):
    """
    Zendeskフォームの処理エンドポイント
    """
    try:
        zenpy_client = get_zenpy_client()

        # リクエスタの作成または検索
        user = zenpy_client.search(type="user", email=form.email)
        if not user:
            user = zenpy_client.users.create({
                "name": f"{form.first_name} {form.last_name}",
                "email": form.email
            })

        # ファイルアップロード処理
        file_ids = []
        if files:
            subdomain = settings.ZENDESK_SUBDOMAIN
            token = settings.ZENDESK_API_TOKEN
            for file in files:
                url = f"https://{subdomain}.zendesk.com/api/v2/uploads.json?filename={file.filename}"
                with file.file as f:
                    response = requests.post(
                        url,
                        headers={"Authorization": f"Bearer {token}"},
                        files={"file": (file.filename, f, file.content_type)},
                    )
                    if response.status_code == 201:
                        upload_token = response.json()["upload"]["token"]
                        file_ids.append(upload_token)
                    else:
                        raise HTTPException(status_code=500, detail="ファイルアップロードに失敗しました")

        # チケットを作成
        ticket_data = {
            "subject": form.subject,
            "description": form.description,
            "priority": "normal",
            "requester_id": user.id,
        }

        if file_ids:
            ticket_data["uploads"] = file_ids

        new_ticket = zenpy_client.tickets.create(ticket_data)

        return {
            "status": "success",
            "ticket_id": new_ticket.id,
            "message": "Zendeskチケットが正常に作成されました",
        }

    except Exception as e:
        cloud_logger.log_exception(e)
        raise HTTPException(status_code=500, detail=str(e))