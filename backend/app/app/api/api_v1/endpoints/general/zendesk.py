from fastapi import APIRouter, UploadFile, HTTPException, Form
from pydantic import BaseModel, EmailStr, Field
from zenpy.lib.api_objects import Organization, Ticket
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
    company_name: Optional[str] = Form(None),
    subject: str = Form(..., min_length=1),
    description: str = Form(..., min_length=1),
    files: Optional[Union[UploadFile, List[UploadFile]]] = None,
):
    """
    Zendeskフォームの処理エンドポイント
    """
    try:
        print(f"Using token: {settings.ZENDESK_API_TOKEN}")

        # `files` をリスト形式に統一
        if files and not isinstance(files, list):
            files = [files]

        zenpy_client = get_zenpy_client()

        # 組織（organization）の作成または取得
        organization = None
        if company_name:
            try:
                print(f"Searching for organization with name: {company_name}")
                organizations = zenpy_client.search(type="organization", name=company_name)
                organization = next(iter(organizations), None)  # 最初の結果を取得
                if not organization:
                    print(f"No organization found, creating new one: {company_name}")
                    organization_data = Organization(name=company_name)
                    organization = zenpy_client.organizations.create(organization_data)
                    print(f"New organization created: {organization}")
            except Exception as e:
                print(f"Error during organization search or creation: {str(e)}")
                cloud_logger.log_exception(e)
                raise HTTPException(
                    status_code=500,
                    detail=f"組織の検索または作成中にエラーが発生しました: {str(e)}",
                )

        # リクエスタ（問い合わせ者）の作成または検索
        user = None
        try:
            print(f"Searching for user with email: {email}")
            users = zenpy_client.search(type="user", email=email)
            user = next(iter(users), None)  # 最初の結果を取得
            if not user:
                print(f"No user found, creating new user: {first_name} {last_name}")
                user_data = {
                    "name": f"{first_name} {last_name}",
                    "email": email,
                }
                if organization:
                    user_data["organization_id"] = organization.id
                user = zenpy_client.users.create(user_data)
                print(f"New user created: {user}")
        except Exception as e:
            print(f"Error during user search or creation: {str(e)}")
            cloud_logger.log_exception(e)
            raise HTTPException(
                status_code=500,
                detail=f"ユーザーの検索または作成中にエラーが発生しました: {str(e)}",
            )

        # ファイルアップロード処理
        file_ids = []
        if files:
            subdomain = settings.ZENDESK_SUBDOMAIN
            token = settings.ZENDESK_API_TOKEN
            email_auth = settings.ZENDESK_EMAIL

            for file in files:
                try:
                    print(f"Uploading file: {file.filename}")
                    url = f"https://{subdomain}.zendesk.com/api/v2/uploads.json?filename={file.filename}"
                    auth = (f"{email_auth}/token", token)
                    with file.file as f:
                        response = requests.post(
                            url,
                            auth=auth,
                            files={"file": (file.filename, f, file.content_type)},
                        )
                        if response.status_code == 201:
                            upload_token = response.json()["upload"]["token"]
                            file_ids.append(upload_token)
                            print(f"File uploaded successfully: {file.filename}, Token: {upload_token}")
                        else:
                            error_msg = f"Failed to upload file {file.filename}: {response.text}"
                            print(error_msg)
                            raise HTTPException(status_code=500, detail=error_msg)
                except Exception as e:
                    print(f"Error during file upload: {str(e)}")
                    cloud_logger.log_exception(e)
                    raise HTTPException(
                        status_code=500,
                        detail=f"ファイルアップロード中にエラーが発生しました: {str(e)}",
                    )

        # チケットを作成
        try:
            print("Creating ticket...")
            file_info = "\n".join([f"- 添付ファイル: {file.filename}" for file in files]) if files else "添付ファイル: なし"
            full_description = (
                f"First Name: {first_name}\n"
                f"Last Name: {last_name}\n"
                f"Email: {email}\n"
                f"Company Name: {company_name or 'なし'}\n"
                f"Subject: {subject}\n"
                f"Description: {description}\n"
                f"{file_info}"
            )
            ticket = Ticket(
                subject=subject,
                description=full_description,
                priority="normal",
                requester_id=user.id,
            )
            if file_ids:
                ticket.uploads = file_ids

            new_ticket = zenpy_client.tickets.create(ticket)
            print(f"TicketAudit object: {new_ticket}")
            print(f"TicketAudit.ticket: {new_ticket.ticket}")

            created_ticket = new_ticket.ticket
            if not created_ticket:
                raise HTTPException(
                    status_code=500,
                    detail="チケットは作成されましたが、チケット情報を取得できませんでした。",
                )

            print(f"Ticket created successfully: {created_ticket.id}")
            return {
                "status": "success",
                "ticket_id": created_ticket.id,
                "message": "Zendeskチケットが正常に作成されました",
            }
        except Exception as e:
            print(f"Error during ticket creation: {str(e)}")
            cloud_logger.log_exception(e)
            raise HTTPException(
                status_code=500,
                detail=f"チケット作成中にエラーが発生しました: {str(e)}",
            )

    except Exception as e:
        # 予期しないエラーのログ
        print(f"Unexpected error: {str(e)}")
        cloud_logger.log_exception(e)
        raise HTTPException(status_code=500, detail=f"予期しないエラーが発生しました: {str(e)}")