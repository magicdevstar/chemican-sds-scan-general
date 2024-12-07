from libs.zendesk import get_zenpy_client
from fastapi import HTTPException, UploadFile
import requests
from typing import List, Optional, Tuple
from app.core.config import settings


def create_requester(name: str, email: str):
    """問い合わせ者（リクエスタ）を検索または作成"""
    zenpy_client = get_zenpy_client()

    try:
        # メールでリクエスタを検索
        user = zenpy_client.search(type="user", email=email)
        if user:
            return user[0]

        # 新規リクエスタを作成
        new_user = zenpy_client.users.create({"name": name, "email": email})
        return new_user

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"リクエスタの作成に失敗しました: {str(e)}")


def upload_files(files: Optional[List[UploadFile]]) -> List[str]:
    """Zendeskにファイルをアップロードし、トークンを返す"""
    if not files:
        return []

    subdomain = settings.ZENDESK_SUBDOMAIN
    token = settings.ZENDESK_API_TOKEN
    file_ids = []

    for file in files:
        try:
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
                    status_code=response.status_code,
                    detail=f"ファイル {file.filename} のアップロードに失敗しました: {response.text}",
                )

        except Exception as e:
            raise HTTPException(status_code=500, detail=f"ファイルアップロードに失敗しました: {str(e)}")

    return file_ids


def create_ticket(
    name: str,
    email: str,
    subject: str,
    description: str,
    priority: str = "normal",
    file_uploads: Optional[List[UploadFile]] = None,
) -> dict:
    """Zendeskチケットを作成"""
    zenpy_client = get_zenpy_client()

    # リクエスタを取得または作成
    requester = create_requester(name, email)

    # ファイルをアップロードしてIDを取得
    file_ids = upload_files(file_uploads)

    # チケットデータの作成
    ticket_data = {
        "subject": subject,
        "description": description,
        "priority": priority,
        "requester_id": requester.id,
    }

    if file_ids:
        ticket_data["uploads"] = file_ids

    try:
        # チケットを作成
        ticket = zenpy_client.tickets.create(ticket_data)
        return {"ticket_id": ticket.id, "message": "Zendeskチケットが正常に作成されました"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"チケットの作成に失敗しました: {str(e)}")
