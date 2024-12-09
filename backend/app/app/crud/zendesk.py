from libs.zendesk import get_zenpy_client
from fastapi import HTTPException, UploadFile
import requests
from typing import List, Optional, Tuple
from app.core.config import settings
from zenpy.lib.exception import APIException
from zenpy.lib.api_objects import Ticket

def create_requester(name: str, email: str):
    """問い合わせ者（リクエスタ）を検索または作成"""
    zenpy_client = get_zenpy_client()

    try:
        # ユーザーを検索
        users = zenpy_client.search(type="user", email=email)
        if users:
            return users[0]  # 最初の結果を返す

        # ユーザーが見つからない場合、新規作成
        new_user = zenpy_client.users.create({"name": name, "email": email})
        return new_user

    except APIException as e:
        raise HTTPException(status_code=500, detail=f"リクエスタ作成に失敗しました: {e.response.json() if e.response else str(e)}")

def upload_files(files: Optional[List[UploadFile]]) -> List[str]:
    """Zendeskにファイルをアップロードし、トークンを返す"""
    if not files:
        return []

    zenpy_client = get_zenpy_client()
    file_ids = []

    for file in files:
        try:
            # ファイルアップロード用のリクエストを直接送信
            url = f"https://{settings.ZENDESK_SUBDOMAIN}.zendesk.com/api/v2/uploads.json?filename={file.filename}"
            auth = (f"{settings.ZENDESK_EMAIL}/token", settings.ZENDESK_API_TOKEN)

            with file.file as f:
                response = requests.post(
                    url,
                    auth=auth,  # Basic 認証形式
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

        except requests.RequestException as e:
            raise HTTPException(status_code=500, detail=f"ファイルアップロード中にエラーが発生しました: {str(e)}")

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

    try:
        # リクエスタを取得または作成
        requester = create_requester(name=name, email=email)

        # ファイルをアップロードしてIDを取得
        file_ids = upload_files(file_uploads)

        # チケットデータの作成
        ticket = Ticket(
            subject=subject,
            description=description,
            priority=priority,
            requester_id=requester.id,
        )

        if file_ids:
            ticket.uploads = file_ids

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