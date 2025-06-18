import datetime
import os
import textwrap
import uuid
from typing import Any, List, TypedDict

import pandas
from sqlalchemy.sql.functions import current_user

from app import crud, schemas
from app.api import deps
from app.constant.enum import RoleId, Permission, UsedTokenType, AnalaysisEmailRequestStatus
from app.constant.regex import PHONE_NUMBER_PATTERN, POSITION_PATTERN
from app.core.config import settings
from app.core.security import generate_jwt_token, get_random_password_string, get_password_hash
from app.core import auth
from app.models.company import Company
from app.models.user import User
from app.schemas.user_search_criteria import (UserSearchCriteriaCreate,
                                              UserSearchCriteriaResponse,
                                              UserSearchCriteriaCreateRequest,
                                              UserSearchCriteriaUpdateRequest)
from app.utils.sanatizer import escape_html
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from app.plugin.hubspot import (api_search_contact_by_email,
                                api_update_contact_properties,
                                api_update_contact_status, create_new_contact,
                                update_contact_due_to_plan_change)
from app.plugin.slack import sendError, sendSlackNotification
from app.schemas import DepartmentUserCreate
from app.schemas.user import UserCreate, UserUpdate
from app.utils.regex import disallow_characters
from app.utils.sanatizer import escape_html_for_outlook
from chardet import UniversalDetector
from fastapi import APIRouter, BackgroundTasks, Depends, File, status, UploadFile
from fastapi.responses import JSONResponse, Response
from phonenumbers import PhoneNumberFormat, format_number, parse
from pydantic import BaseModel, Field, ValidationError, field_validator
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session
from app.utils.translator import Translator
from fastapi.encoders import jsonable_encoder
from app.constant.constant import SUPPORT_LOGIN_ERROR_URL

router = APIRouter()
cloud_logger = CloudLogger()


@router.get(
    "",
    response_model=List[schemas.user.UserResponseWithTfaInfo],
)
def get_company_users(
    *,
    company_id: str = "",
    db: Session = Depends(deps.get_db),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    try:
        permissions = [p.id for p in current_user.role.permissions]
        has_user_read_2fa_info_permission = Permission.USER_READ_2FA_INFO.value in permissions or Permission.ALL_PRIVILEGES.value in permissions
        res = crud.company.get_company_users(db=db, company_id=company_id)
        if not has_user_read_2fa_info_permission:
            for user in res:
                del user.tfa_phone_number
        else:
            user_uuids = [user.uuid for user in res]
            clerk_users = auth.get_clerk_users_by_uuid(user_uuids)
            # Attach tfa info to user response
            for user in res:
                clerk_user = next(
                    (clerk_user for clerk_user in clerk_users if clerk_user.external_id == user.uuid), None)
                if clerk_user:
                    # To determine if the user has sms codes enabled, we need to see if he has at least one `phone_number` that has `reserved_for_second_factor` set to `true`.
                    sms_code_enabled = any(
                        phone_number.reserved_for_second_factor for phone_number in clerk_user.phone_numbers
                    )
                    user.totp_enabled = clerk_user.totp_enabled
                    user.sms_code_enabled = sms_code_enabled
                    user.two_factor_enabled = clerk_user.two_factor_enabled
                    user.backup_code_enabled = clerk_user.backup_code_enabled

        return res

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'), )


class CreateCompanyUserBody(BaseModel):
    first_name: str = Field(default="", min_length=1, pattern=disallow_characters([","]))
    last_name: str = Field(default="", min_length=1, pattern=disallow_characters([","]))
    middle_name: str = Field(default="", pattern=disallow_characters([","]))
    email: EmailStr = Field(default=None)
    departments: List[str] = Field(default=[])
    is_subscribe: bool
    position: str = Field(default="", pattern=POSITION_PATTERN)
    phone: str = Field(default="", pattern=PHONE_NUMBER_PATTERN)
    role_id: int = Field(default=RoleId.USER_VIEWER, ge=RoleId.USER_VIEWER, le=RoleId.USER_ADMIN)

    @field_validator("first_name")
    def first_name_validator(cls, value):
        return escape_html(value)

    @field_validator("last_name")
    def last_name_validator(cls, value):
        return escape_html(value)

    @field_validator("middle_name")
    def middle_name_validator(cls, value):
        return escape_html(value)

    @field_validator("email")
    def email_validator(cls, value):
        return escape_html(value)

    @field_validator("position")
    def position_validator(cls, value):
        return escape_html(value)

    @field_validator("phone")
    def phone_validator(cls, value):
        return escape_html(value)


@router.post("", response_model=schemas.user.UserResponse)
def create_company_user(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    body: CreateCompanyUserBody,
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_user_invite_permission),
    is_active_user_permission_feature=Depends(deps.is_active_user_permission_feature),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        first_name(str): 招待したユーザーの姓
        last_name(str): 招待したユーザーの名
        middle_name(str): 招待したユーザーのミドルネーム
        email(str): 招待したユーザーのemail
        departments(List[str]): 招待したユーザーのdepartment uuid list
        position(str): 招待したユーザーのposition
        phone(str): 招待したユーザーのphone
        is_subscribe(bool): 分析結果配信メール配信希望
        role_id(int): 招待したユーザーのrole_id
    Returns:
        None
    """
    try:
        if not is_active_user_permission_feature and body.role_id != RoleId.USER_ADMIN:
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content="403 Forbidden",
            )

        user = crud.user.get_by_email(db, email=body.email)
        if user:
            return JSONResponse(
                status_code=400,
                content=Translator.t('messages.username_already_exists'),
            )
        
        user_id = str(uuid.uuid4())
        password = get_random_password_string(10)
        user_in = UserCreate(
            uuid=user_id,
            first_name=body.first_name,
            last_name=body.last_name,
            middle_name=body.middle_name,
            email=body.email,
            position=body.position,
            phone=body.phone,
            company_id=company_id,
            password=password,
            is_subscribe=body.is_subscribe,
            is_active=False,
            role_id=body.role_id,
        )
        user = crud.user.create(db, obj_in=user_in)

        company_departments = crud.department.get_by_company_id(db, company_id=company_id)
        company_department_id_set = {d.uuid for d in company_departments}
        # 企業に紐づく部署が存在しない場合はエラー
        for d_in in body.departments:
            if d_in not in company_department_id_set:
                return JSONResponse(
                    status_code=400,
                    content=Translator.t('messages.bad_request'),
                )
        # Slack 通知用に所属する部署名を保持
        join_department_names = []
        for d in company_departments:
            if d.uuid in body.departments:
                join_department_names.append(d.name)

        department_user_in_list = [schemas.department_user.DepartmentUserCreate(
            department_id=d,
            user_id=user_id
        ) for d in body.departments]
        if department_user_in_list:
            crud.department_user.bulk_create(db, list_obj_in=department_user_in_list)

        activation_token = generate_jwt_token(
            db=db,
            user_uuid=user_id,
            used_token_type=UsedTokenType.ACTIVATION.value,
            delta=datetime.timedelta(hours=24),
            company_id=user.company_id,
        )

        auth.create_clerk_user(user_id, company_id, body.email,
                               get_password_hash(password))

        send_email(
            toList=[body.email],
            subject=Translator.t('messages.user_invitation_message').format(current_user.last_name),
            mime_type="html",
            content=generate_create_user_mail_body(
                body.last_name,
                escape_html_for_outlook(password),
                activation_token,
            ),
        )

        company = crud.company.get_by_uuid(db=db, uuid=company_id,)

        hubspot_url = "Error：詳細を確認してください"
        # HubSpot関連処理（業務エラーにしない）
        try:
            contact = api_search_contact_by_email(body.email)
            contact_exists = contact.total > 0

            if contact_exists:
                contact_id = contact.results[0].id
                hs_lead_status = contact.results[0].properties.get("hs_lead_status")
                department = contact.results[0].properties.get("busyo")
                jobtitle = contact.results[0].properties.get("jobtitle")
                properties = {"tenant_id": company_id}

                if hs_lead_status is None:
                    properties["hs_lead_status"] = "NEW"
                if department is None or department == "":
                    properties["busyo"] = "/".join(join_department_names)
                if jobtitle is None or jobtitle == "":
                    properties["jobtitle"] = body.position

                if properties:
                    contact = api_update_contact_properties(contact_id=contact_id, properties=properties)

                hubspot_url = (
                    f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
                )
            else:
                service_name = "無料プラン"
                contact = create_new_contact(
                    mail=body.email,
                    company=company.name,
                    phone=body.phone,
                    firstname=body.first_name,
                    lastname=body.last_name,
                    department="/".join(join_department_names),
                    position=body.position,
                    service_name=service_name,
                )

                if contact is not None:
                    contact_id = contact.id
                    # tenant_idを追加
                    properties = {"tenant_id": company_id}
                    api_update_contact_properties(contact_id=contact_id, properties=properties)

                    hs_lead_status = contact.properties.get("hs_lead_status")
                    # hs_lead_statusがNoneの場合のみステータスをNEWに変更する
                    if hs_lead_status is None:
                        contact = api_update_contact_status(
                            contact_id=contact_id, status="NEW"
                        )
                    hubspot_url = (
                        f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
                    )
        except:
            sendError(
                url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
                text=Translator.t('messages.hubspot_api_failure_user_invitation').format(company.name, company_id, user_id),
            )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=Translator.t('messages.new_user_added_info').format(company.name, body.last_name + body.middle_name + body.first_name, body.email, ','.join(join_department_names), body.position, body.phone, RoleId(body.role_id).to_name(), hubspot_url),
        )

        db.commit()

        # 有償プランの場合、Hubspotのステータスを変更する
        if company.plan_id > 0:
            try:
                update_contact_due_to_plan_change(contact_id, user.company_id, "customer")
            except:
                sendError(
                    url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
                    text=Translator.t('messages.hubspot_api_failure_user_invitation').format(company.name, company_id, user_id),

                )

        return user

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


class UpdateCompanyUserBody(BaseModel):
    first_name: str = Field(default="", min_length=1, pattern=disallow_characters([","]))
    last_name: str = Field(default="", min_length=1, pattern=disallow_characters([","]))
    middle_name: str = Field(default="", pattern=disallow_characters([","]))
    position: str = Field(default="", pattern=POSITION_PATTERN)
    phone: str = Field(default="", pattern=PHONE_NUMBER_PATTERN)
    department_id_list: List[str] = Field(default=[])
    is_subscribe: bool
    role_id: int = Field(default=RoleId.USER_VIEWER, embed=True, ge=RoleId.USER_VIEWER, le=RoleId.USER_ADMIN)

    @field_validator("first_name")
    def first_name_validator(cls, value):
        return escape_html(value)

    @field_validator("last_name")
    def last_name_validator(cls, value):
        return escape_html(value)

    @field_validator("middle_name")
    def middle_name_validator(cls, value):
        return escape_html(value)

    @field_validator("position")
    def position_validator(cls, value):
        return escape_html(value)

    @field_validator("phone")
    def phone_validator(cls, value):
        return escape_html(value)

@router.post("/{user_id}/reset-password", response_model=schemas.Msg)
def reset_user_password(
    *,
    user_id: str,
    db: Session = Depends(deps.get_db),
    company=Depends(deps.is_company_user),
) -> Any:
    try:
        user = crud.user.get_by_uuid(db, uuid=user_id)
        if user is None:
            return JSONResponse(status_code=404, content={"detail": "User not found."})

        if user.company_id != company.uuid:
            return JSONResponse(status_code=403, content={"detail": "Access denied to this user."})

        random_password = get_random_password_string(12)
        hashed_password = get_password_hash(random_password)
        user.hashed_password = hashed_password
        db.add(user)

        # 発行済のパスワードリセット用トークンを削除してから再発行
        crud.used_user_token.delete_password_reset_token_by_user_id(db, user_id=user_id)
        password_reset_token = generate_jwt_token(
            db=db,
            user_uuid=user.uuid,
            used_token_type=UsedTokenType.PASSWORD_RESET.value,
            delta=datetime.timedelta(
                days=0, hours=0, minutes=settings.EMAIL_RESET_TOKEN_EXPIRE_MINUTES),
            company_id=user.company_id,
        )
        db.commit()

        send_email(
            toList=[user.email],
            subject=Translator.t('messages.password_reset_request').format(user.last_name),
            mime_type="html",
            content=Translator.t('messages.password_reset_email').format(user.last_name, settings.ORIGIN_URL, password_reset_token, settings.ORIGIN_URL)
        )

        res = jsonable_encoder({"msg": "success"})
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )

@router.put("/{user_id}", response_model=schemas.user.UserResponse)
def update_company_user(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    user_id: str = "",
    body: UpdateCompanyUserBody,
    current_user: User = Depends(deps.get_current_active_user),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_user_edit_permission),
    is_active_user_permission_feature=Depends(deps.is_active_user_permission_feature),
) -> Any:
    try:
        if not is_active_user_permission_feature and body.role_id != RoleId.USER_ADMIN:
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content="403 Forbidden",
            )

        user = crud.user.get_by_uuid(db, uuid=user_id)
        if user is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)

        if current_user.uuid == user_id and body.role_id != user.role_id:
            return JSONResponse(status_code=400, content="Bad Request",)

        user_in = schemas.UserUpdate(
            first_name=body.first_name,
            last_name=body.last_name,
            middle_name=body.middle_name,
            position=body.position,
            phone=body.phone,
            role_id=body.role_id,
            is_subscribe=body.is_subscribe,
            # 以下の項目は更新しない
            uuid=user.uuid,
            company_id=user.company_id,
            is_active=user.is_active,
            tfa_phone_number=user.tfa_phone_number,
            email=user.email,
        )

        user = crud.user.update(db, db_obj=user, obj_in=user_in)

        crud.department_user.update(db, user_id=user_id, list_obj_in=[schemas.department_user.DepartmentUserCreate(
            department_id=d,
            user_id=user_id
        ) for d in body.department_id_list])

        if (body.role_id not in RoleId.get_user_admin()):
            crud.company_periodic_export_setting.disable_all_related_user_id(
                db, company_id=company_id, user_id=user_id
            )

        db.commit()
        return user

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


@router.delete("/{email}", response_model=schemas.user.UserResponse)
def delete_company_user(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    email: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_user_delete_permission),
) -> Any:
    """企業所属のユーザーを削除する

    削除対象のユーザーが定期エクスポート設定を作成していた場合、該当するエクスポートを無効にする

    Args:
        company_id(str): companyテーブルのuuid。
        email(str): 削除するユーザーのemail
    Returns:
        None
    """
    try:
        user = crud.user.get_by_email(db, email=email)
        if user is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)

        user = crud.user.delete(db, email=email)
        crud.company_periodic_export_setting.disable_all_related_user_id(
            db=db, company_id=company_id, user_id=user.uuid
        )

        company = crud.company.get_by_uuid(db=db, uuid=company_id)

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=Translator.t('messages.user_deleted_info').format(company.name, user.last_name + user.middle_name + user.first_name, user.email)
        )

        auth.delete_clerk_user(
            user_uuid=user.uuid
        )

        db.commit()

        return user

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


@router.get("/csv/download")
def get_company_users_csv(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_user_csv_permission),
) -> Any:
    try:
        # TODO: テスト
        users = crud.company.get_company_users(db=db, company_id=company_id)
        data = [{
            "メールアドレス": user.email,
            "姓": user.last_name,
            "名": user.first_name,
            "ミドルネーム": user.middle_name,
            "部署": ",".join([d.name for d in user.departments]),
            "役職": user.position,
            "電話番号": format_number(parse(user.phone, "JP"), PhoneNumberFormat.NATIONAL) if user.phone else "",
            "権限": RoleId(user.role_id).to_name(),
            "分析結果メール": AnalaysisEmailRequestStatus.to_str(user.is_subscribe),
            "新規登録時は新規と入力": "",
        } for user in users]
        # NOTES: 文字コードの変換はフロントエンドで行う
        content = pandas.DataFrame(data).to_csv(index=False)
        return Response(
            content=content,
            headers={
                "Content-Type": "text/csv",
                "Content-Disposition": 'attachment; filename="users.csv"'},
            media_type="text/csv",
        )

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


class CsvUserCreateInfo(TypedDict):
    user: UserCreate
    departments: List[DepartmentUserCreate]
    department_name: str  # Hubspot登録で利用する部署名


class CsvUserUpdateInfo(TypedDict):
    user: UserUpdate
    departments: List[DepartmentUserCreate]


# CSV一括登録で新規追加されるユーザをHubSpotに登録する
def bulk_hubspot_registration(company_id: str, company_name: str, plan_id: int, new_user: CsvUserCreateInfo):
    email = new_user["user"].email
    department_name = new_user["department_name"]

    try:
        contact = api_search_contact_by_email(email)
        contact_exists = contact.total > 0

        if contact_exists:
            contact_id = contact.results[0].id
            properties = {"tenant_id": company_id}
            hs_department = contact.results[0].properties.get("busyo")
            hs_position = contact.results[0].properties.get("jobtitle")

            if hs_department is None or hs_department == "":
                properties["busyo"] = department_name
            if hs_position is None or hs_position == "":
                properties["jobtitle"] = new_user["user"].position

            if properties:
                contact = api_update_contact_properties(
                    contact_id=contact_id,
                    properties=properties,
                )

            # TODO 関数名変更
            if plan_id > 0:
                life_cycle_stage = "customer"
                update_contact_due_to_plan_change(contact_id, company_id, life_cycle_stage)

        else:
            contact = create_new_contact(
                mail=email,
                company=company_name,
                phone=new_user["user"].phone,
                firstname=new_user["user"].first_name,
                lastname=new_user["user"].last_name,
                department=department_name,
                position=new_user["user"].position,
                service_name="無料プラン",
            )

            if contact is not None:
                contact_id = contact.id

                properties = {"tenant_id": company_id}
                contact = api_update_contact_properties(
                    contact_id=contact_id,
                    properties=properties,
                )

                hs_lead_status = contact.properties.get("hs_lead_status")
                if hs_lead_status is None:
                    contact = api_update_contact_status(
                        contact_id=contact_id, status="NEW"
                    )

                # TODO 関数名変更
                if plan_id > 0:
                    life_cycle_stage = "customer"
                    update_contact_due_to_plan_change(contact_id, company_id, life_cycle_stage)

    except Exception as e:
        cloud_logger.log_exception(e)
        sendError(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=Translator.t('messages.hubspot_api_failure_csv_registration').format(company_name, company_id, email),
        )
    sendSlackNotification(
        url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
        text=Translator.t('messages.csv_registration_complete').format(company_name, company_id),
    )


def send_activation_mail_bulk(
    company_id: str,
    company_name: str,
    email: str,
    last_name: str,
    password: str,
    activation_token: str,
):
    try:
        to_list = [email]
        activation_link = f"{settings.ORIGIN_URL}/activate/{activation_token}"
        subject = Translator.t('messages.user_invitation_message').format(last_name)
        mime_type = "html"
        content=generate_create_user_mail_body(last_name, escape_html_for_outlook(password), activation_token)

        send_email(
            toList=to_list,
            subject=subject,
            mime_type=mime_type,
            content=content,
        )
    except Exception as e:
        cloud_logger.log_exception(e)
        activation_link = f"{settings.ORIGIN_URL}/#/signup/activation?token={activation_token}"
        sendError(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=Translator.t('messages.csv_registration_failure').format(company_name, company_id, email, password, activation_link),
        )


@router.post("/csv/upload")
async def post_company_users_csv(
    *,
    background_tasks: BackgroundTasks,
    db: Session = Depends(deps.get_db),
    file: UploadFile = File(...),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.get_current_active_user),
    has_permission=Depends(deps.has_user_csv_permission),
    is_active_user_permission_feature=Depends(deps.is_active_user_permission_feature),
) -> Any:
    start_row = 2
    try:
        if file.content_type != 'text/csv':
            return JSONResponse(status_code=400, content={"detail": Translator.t('messages.upload_csv_file')})

        detector = UniversalDetector()
        for chunk in file.file:
            detector.feed(chunk)
            if detector.done:
                break
        detector.close()

        detect_encoding = detector.result['encoding']
        encoding = "cp932"
        # NOTE: 誤検知防止のため、信頼度が高いもののみ採用する
        if detect_encoding != "SHIFT_JIS" and detector.result['confidence'] > 0.9:
            encoding = detect_encoding

        file.file.seek(0) # ファイルポインタを先頭に戻す

        warnings = []
        errors = []
        df = (pandas
              .read_csv(file.file,
                        encoding=encoding,
                        header=0,
                        names=["email", "last_name", "first_name", "middle_name", "departments", "position", "phone", "role", "is_subscribe", "is_new"],
                        dtype={"email": str, "last_name": str, "first_name": str, "middle_name": str, "departments": str, "position": str, "phone": str, "role": str, "is_subscribe": str, "is_new": str})
              .fillna(""))

        emails = df["email"].to_list()
        if len(emails) != len(set(emails)):
            seen = set()
            duplicates = []
            for email in emails:
                if email in seen:
                    duplicates.append(email)
                seen.add(email)
            return JSONResponse(
                status_code=400,
                content={"detail": Translator.t('messages.duplicate_email_in_csv').format(','.join(sorted(set(duplicates))))}
            )

        company = crud.company.get_by_uuid(db=db, uuid=company_id)
        company_name = company.name
        company_plan = company.plan_id
        company_users = crud.company.get_company_users_by_emails(db=db, company_id=company_id, emails=emails)
        company_users_dict = {user.email: user for user in company_users}
        company_departments = crud.department.get_by_company_id(db, company_id=company_id)
        company_departments_dict = {d.name: d for d in company_departments}

        new_users: List[CsvUserCreateInfo] = []
        update_users: List[CsvUserUpdateInfo] = []

        for index, row in df.iterrows():
            is_new = row["is_new"] == "新規"
            email = row["email"]
            user = company_users_dict.get(email)

            row_num = start_row + df.index.get_indexer([index])[0]

            if is_new and user is not None:
                errors.append(Translator.t('messages.already_registered_user').format(row_num))
                continue
            if not is_new and user is None:
                errors.append(Translator.t('messages.user_to_update_not_found').format(row_num))
                continue

            try:
                user_uuid = user.uuid if not is_new else str(uuid.uuid4())
                role_id = RoleId.from_name(row["role"])
                if role_id == -1:
                    errors.append(Translator.t('messages.invalid_role_name').format(row_num))
                    continue
                if not is_active_user_permission_feature and role_id != RoleId.USER_ADMIN:
                    errors.append(Translator.t('messages.invalid_role').format(row_num))
                    continue

                departments = row["departments"].split(",") if row["departments"] else []
                department_in_list = []
                has_department_error = False
                for department_name in departments:
                    department = company_departments_dict.get(department_name)
                    if department is None:
                        errors.append(Translator.t('messages.invalid_department_name').format(row_num))
                        has_department_error = True
                        break
                    department_in_list.append(DepartmentUserCreate(
                        department_id=department.uuid,
                        user_id=user_uuid
                    ))
                if has_department_error:
                    continue

                is_subscribe = AnalaysisEmailRequestStatus.to_value(row["is_subscribe"])

                if is_new:
                    user_in = UserCreate(
                        uuid=user_uuid,
                        first_name=row["first_name"],
                        last_name=row["last_name"],
                        middle_name=row["middle_name"],
                        email=row["email"],
                        position=row["position"],
                        phone=row["phone"],
                        company_id=company_id,
                        password=get_random_password_string(10),
                        is_subscribe=is_subscribe,
                        is_active=False,
                        role_id=role_id,
                    )
                    new_users.append(
                        {
                            "user": user_in,
                            "departments": department_in_list,
                            "department_name": "/".join(departments),
                        }
                    )
                else:
                    user_in = UserUpdate(
                        first_name=row["first_name"],
                        last_name=row["last_name"],
                        middle_name=row["middle_name"],
                        position=row["position"],
                        phone=row["phone"],
                        role_id=role_id,
                        is_subscribe=is_subscribe,
                        # 以下の項目は更新しない
                        uuid=user.uuid,
                        email=user.email,
                        company_id=user.company_id,
                        is_active=user.is_active,
                        tfa_phone_number=user.tfa_phone_number,
                    )

                    if is_changed_user(
                        user=user,
                        update_user=user_in,
                        update_departments=departments,
                    ):
                        update_users.append({"user": user_in, "departments": department_in_list})
                    else:
                        warnings.append(Translator.t('messages.unchanged_user_skipped').format(row_num))

            except ValidationError as e:
                error_properties = []
                for error in e.errors():
                    if error['loc'][0] == "email":
                        error_properties.append(Translator.t('messages.email_address'))
                    elif error['loc'][0] == "last_name":
                        error_properties.append(Translator.t('messages.family_name'))
                    elif error['loc'][0] == "first_name":
                        error_properties.append(Translator.t('messages.first_name'))
                    elif error['loc'][0] == "middle_name":
                        error_properties.append(Translator.t('messages.middle_name'))
                    elif error['loc'][0] == "position":
                        error_properties.append(Translator.t('messages.position'))
                    elif error['loc'][0] == "phone":
                        error_properties.append(Translator.t('messages.phone_number'))
                    elif error['loc'][0] == "role_id":
                        error_properties.append(Translator.t('messages.role'))
                    elif error['loc'][0] == "is_subscribe":
                        error_properties.append(Translator.t('messages.is_subscribe'))

                errors.append(Translator.t('messages.invalid_properties').format(row_num, ", ".join(error_properties)))
            except Exception as e:
                errors.append(Translator.t('messages.error_message').format(row_num, str(e)))

        if errors:
            return JSONResponse(status_code=400, content={"detail": errors})

        split_size = 100
        if new_users:
            for i in range(0, len(new_users), split_size):
                new_list = new_users[i:i + split_size]
                user_in_list = [user_in["user"] for user_in in new_list]
                # 部署はユーザーごとに配列で持っているため、1次元化する
                department_in_list: List[DepartmentUserCreate] = sum([department_in["departments"] for department_in in new_list], [])

                crud.user.bulk_create(db, list_obj_in=user_in_list)
                crud.department_user.bulk_create(db, list_obj_in=department_in_list)

        if update_users:
            for i in range(0, len(update_users), split_size):
                update_list = update_users[i:i + split_size]
                user_in_list = [user_in["user"] for user_in in update_list]
                department_in_list: List[DepartmentUserCreate] = sum([department_in["departments"] for department_in in update_list], [])

                crud.user.bulk_update(db, list_obj_in=user_in_list)
                crud.department_user.bulk_update(db, list_obj_in=department_in_list)

        for new_user in new_users:
            # 新規登録ユーザーにメール送信
            email = new_user["user"].email
            last_name = new_user["user"].last_name
            password = new_user["user"].password
            activation_token = generate_jwt_token(
                db=db,
                user_uuid=new_user["user"].uuid,
                used_token_type=UsedTokenType.ACTIVATION.value,
                delta=datetime.timedelta(hours=24),
                company_id=company_id,
            )
            background_tasks.add_task(
                send_activation_mail_bulk,
                company_id=company_id,
                company_name=company_name,
                email=email,
                last_name=last_name,
                password=password,
                activation_token=activation_token,
            )
            background_tasks.add_task(
                auth.create_clerk_user,
                user_uuid=new_user["user"].uuid,
                company_uuid=company_id,
                email=email,
                hashed_password=get_password_hash(password),
            )

            # 新規登録ユーザーをHubspotに登録
            background_tasks.add_task(bulk_hubspot_registration, company_id, company_name, company_plan, new_user)

        result = textwrap.dedent(Translator.t('messages.csv_upload_summary').format(len(df), len(new_users), len(update_users), len(warnings)))
        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=Translator.t('messages.csv_upload_result').format(company.name, result),
        )

        db.commit()

        return JSONResponse(status_code=200, content=result)
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


def is_changed_user(
    user: User,
    update_user: UserUpdate,
    update_departments: List[str]
) -> bool:
    user_departments = ",".join(sorted([d.name for d in user.departments]))
    new_user_departments = ",".join(sorted(update_departments))
    if user_departments != new_user_departments:
        return True

    return (user.first_name != update_user.first_name
            or user.last_name != update_user.last_name
            or user.middle_name != update_user.middle_name
            or user.position != update_user.position
            or user.phone != update_user.phone
            or user.role_id != update_user.role_id
            or user.is_subscribe != update_user.is_subscribe
            )


def generate_create_user_mail_body(
    last_name: str,
    password: str,
    activation_token: str,
) -> str:
    return textwrap.dedent(Translator.t('messages.registration_email').format(
        last_name=last_name,
        origin_url=settings.ORIGIN_URL,
        token=activation_token,
        password=password,
        support_url=SUPPORT_LOGIN_ERROR_URL
    ))


@router.get("/{user_id}/search-criteria", response_model=List[UserSearchCriteriaResponse])
def get_user_search_criteria(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    user_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.get_current_active_user),
    is_active_user_search_criteria_feature=Depends(deps.is_active_user_search_criteria_feature),
):
    try:
        if not is_active_user_search_criteria_feature:
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content="403 Forbidden",
            )

        if current_user.company_id != company_id or current_user.uuid != user_id:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'))

        user = crud.user.get_by_uuid(db, uuid=user_id)
        if user is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'))

        search_criteria = crud.user_search_criteria.get_all_by_user_id(db, user_id=user_id)

        return search_criteria

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=500, content=Translator.t('messages.internal_server_error'),)



@router.post("/{user_id}/search-criteria", response_model=UserSearchCriteriaResponse)
def create_user_search_criteria(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    user_id: str = "",
    body: UserSearchCriteriaCreateRequest,
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.get_current_active_user),
    is_active_user_search_criteria_feature=Depends(deps.is_active_user_search_criteria_feature),
):
    try:
        if not is_active_user_search_criteria_feature:
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content="403 Forbidden",
            )

        if current_user.company_id != company_id or current_user.uuid != user_id:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'))

        user = crud.user.get_by_uuid(db, uuid=user_id)
        if user is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'))

        criteria = crud.user_search_criteria.get_by_name(db, name=body.name, user_id=user_id)
        if criteria is not None:
            return JSONResponse(status_code=400, content={"detail": Translator.t('messages.search_criteria_already_exists')})

        # assignee_users に含まれるユーザーが企業に所属しているか確認
        company_users = crud.company.get_company_users(db=db, company_id=company_id)
        company_user_id_set = {u.uuid for u in company_users}
        for assignee_user_id in body.criteria.assignee_users:
            if assignee_user_id not in company_user_id_set:
                return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'))

        # department_uuids に含まれる部署が企業に所属しているか確認
        company_departments = crud.department.get_by_company_id(db, company_id=company_id)
        company_department_id_set = {d.uuid for d in company_departments}
        for department_id in body.criteria.department_uuids:
            if department_id not in company_department_id_set:
                return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'))

        # dynamic_list_ids に含まれるチェックリストが企業に所属しているか確認
        dynamic_lists = crud.dynamic_list.get_multi_by_company_id(db, company_id=company_id, skip=None, limit=None, show_all=False)
        dynamic_list_id_set = {d.id for d in dynamic_lists}
        for dynamic_list_id in body.criteria.dynamic_list_ids:
            if dynamic_list_id not in dynamic_list_id_set:
                return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'))

        # tag_ids に含まれるタグが企業に所属しているか確認
        tags = crud.tag.get_company_tags(db, company_id=company_id)
        tag_id_set = {t.id for t in tags}
        for tag_id in body.criteria.tag_ids:
            if tag_id not in tag_id_set:
                return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'))


        json = jsonable_encoder(body.criteria)
        user_search_criteria = crud.user_search_criteria.create(db, obj_in=UserSearchCriteriaCreate(
            company_id=company_id,
            user_id=user_id,
            name=body.name,
            criteria=json,
        ))

        db.commit()
        return user_search_criteria

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=500, content=Translator.t('messages.internal_server_error'),)


@router.put("/{user_id}/search-criteria/{user_search_criteria_id}", response_model=UserSearchCriteriaResponse)
def update_user_search_criteria(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    user_id: str = "",
    user_search_criteria_id: str = "",
    body: UserSearchCriteriaUpdateRequest,
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.get_current_active_user),
    is_active_user_search_criteria_feature=Depends(deps.is_active_user_search_criteria_feature),
):
    try:
        if not is_active_user_search_criteria_feature:
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content="403 Forbidden",
            )

        if current_user.company_id != company_id or current_user.uuid != user_id:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'))

        user = crud.user.get_by_uuid(db, uuid=user_id)
        if user is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'))

        criteria = crud.user_search_criteria.get_by_name(db, name=body.name, user_id=user_id)
        if criteria is not None and criteria.uuid != user_search_criteria_id:
            return JSONResponse(status_code=400, content={"detail": Translator.t('messages.search_criteria_already_exists')})

        user_search_criteria = crud.user_search_criteria.update_name(db=db, id=user_search_criteria_id, name=body.name)
        db.commit()

        return user_search_criteria


    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=500, content=Translator.t('messages.internal_server_error'), )


@router.delete("/{user_id}/search-criteria/{user_search_criteria_id}")
def delete_user_search_criteria(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    user_id: str = "",
    user_search_criteria_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.get_current_active_user),
    is_active_user_search_criteria_feature=Depends(deps.is_active_user_search_criteria_feature),
):
    try:
        if not is_active_user_search_criteria_feature:
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content="403 Forbidden",
            )

        if current_user.company_id != company_id or current_user.uuid != user_id:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'))

        user = crud.user.get_by_uuid(db, uuid=user_id)
        if user is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'))

        crud.user_search_criteria.delete(db, id=user_search_criteria_id)
        db.commit()
        return JSONResponse(status_code=200, content=Translator.t('messages.success_message'))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=500, content=Translator.t('messages.internal_server_error'),)
