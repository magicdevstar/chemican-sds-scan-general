from fastapi import APIRouter, UploadFile, HTTPException, Form
from pydantic import BaseModel, EmailStr, Field
from app.libs.zendesk import get_zenpy_client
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
    company_name: Optional[str] = Form(None),  # `company_name` を活用
    subject: str = Form(..., min_length=1),
    description: str = Form(..., min_length=1),
    files: Optional[Union[UploadFile, List[UploadFile]]] = None,  # 単一またはリスト形式を受け入れる
):
    """
    Zendeskフォームの処理エンドポイント
    """
    try:
        # `files` をリスト形式に統一
        if files and not isinstance(files, list):
            files = [files]

        zenpy_client = get_zenpy_client()

        # 組織（organization）の作成または取得
        organization = None
        if company_name:
            # 組織を名前で検索
            organizations = zenpy_client.search(type="organization", name=company_name)
            if organizations:
                organization = organizations[0]
            else:
                # 組織が見つからない場合、新規作成
                organization = zenpy_client.organizations.create({"name": company_name})

        # リクエスタ（問い合わせ者）の作成または検索
        user = zenpy_client.search(type="user", email=email)
        if not user:
            user_data = {
                "name": f"{first_name} {last_name}",
                "email": email,
            }
            if organization:
                user_data["organization_id"] = organization.id  # 組織を関連付け
            user = zenpy_client.users.create(user_data)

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
                        raise HTTPException(
                            status_code=500,
                            detail=f"ファイル {file.filename} のアップロードに失敗しました",
                        )

        # チケットを作成
        ticket_data = {
            "subject": subject,
            "description": description,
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