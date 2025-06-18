from datetime import datetime, timedelta, timezone
from typing import Generator, Optional

from app import crud, models, schemas
from app.constant.enum import BlockType, CompanyFeatureId, RoleId, Permission, UsedTokenType
from app.core import security
from app.core.config import settings
from app.db.session import SessionLocal
from fastapi import Depends, HTTPException, Request, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from pydantic import ValidationError
from pydantic.networks import IPv4Address, IPv6Address
from ipaddress import ip_address
from sqlalchemy.orm import Session
from app.utils.translator import Translator

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_SERVER_PATH_PREFIX}/login/access-token"
)


def get_db() -> Generator:
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()


def get_current_user(
    db: Session = Depends(get_db), token: str = Depends(reusable_oauth2)
) -> models.User:
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        token_data = schemas.TokenPayload(**payload)
    except jwt.ExpiredSignatureError as e:
        print(e)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=Translator.t('messages.login_expired'),
        )
    except (jwt.JWTError, ValidationError) as e:
        print(e)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=Translator.t('messages.invalid_token'),
        )

    user = crud.user.get_by_uuid(db, uuid=token_data.sub)
    if not user:
        raise HTTPException(status_code=404, detail=Translator.t('messages.user_not_found'))

    token = crud.used_user_token.get_by_id_and_user_id_and_type(
        db,
        id=token_data.jti,
        user_id=user.uuid,
        type=UsedTokenType.ACCESS_TOKEN.value
    )
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=Translator.t('messages.login_expired'),
        )

    # TODO: 強制ログアウトは used_user_token で管理するため削除する
    if user.blocked is not None:
        if user.blocked.block_type == BlockType.FORCE_LOGOUT:
            crud.blocked_user.delete_by_user_id(db, user_id=user.uuid)
            db.commit()
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="ログインの有効期限が切れました。再度ログインをしてください"
            )

    return user


def get_current_active_user(
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail=Translator.t('messages.inactive_user'))
    return current_user


def get_current_user_permissions(
    current_user: models.User = Depends(get_current_user),
):
    permissions = [Permission[p.id] for p in current_user.role.permissions]
    return permissions


def is_company_user(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    company_id: str = "",
) -> models.Company:
    company = crud.company.get_by_uuid(
        db=db,
        uuid=current_user.company_id,
    )

    if company.uuid != company_id:
        raise HTTPException(status_code=403, detail=Translator.t('messages.not_company_user'))
    return company


def is_auth(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    user_id: str = "",
) -> models.User:
    user = crud.user.get_by_uuid(
        db=db,
        uuid=user_id,
    )
    if user is None:
        raise HTTPException(status_code=403, detail=Translator.t('messages.not_user'))

    if user.uuid != current_user.uuid:
        raise HTTPException(status_code=403, detail=Translator.t('messages.not_user'))
    return user


async def get_client_ip(
        request: Request,
        current_user: models.User = Depends(get_current_user),
    ) -> str:
    """
    Helper function to get the client's IP address
    """
    try:
        # Fastlyがリクエストを受信した場合は、fastly-client-ipヘッダーからIPアドレスを取得する
        client_ip = request.headers.get("fastly-client-ip")
        if not client_ip:
            # X-Forwarded-For ヘッダーの処理
            xff = request.headers.get("X-Forwarded-For")
            if xff:
                ip_list = [ip.strip() for ip in xff.split(",") if ip.strip()]
                client_ip = None

                # company_id が大建工業のものであれば、接続元IPを X-Forwarded-For の末尾側から探索する。
                # Zscaler のようなクラウドプロキシを使用しており、出口IP（SIPA IP）が末尾に現れる構成に対応。
                if current_user.company_id == "5ef94ffc-12f3-4926-bbf0-86ad7803c90f":
                    search_list = reversed(ip_list)
                else:
                    search_list = ip_list

                # グローバルIPアドレスを順に探索
                for ip_candidate in search_list:
                    try:
                        ip_obj = ip_address(ip_candidate)
                        if not ip_obj.is_private:
                            client_ip = ip_candidate
                            break
                    except ValueError:
                        continue
                # どれもグローバルIPでなければ、最後のIPを採用（Zscaler SIPA対策）
                if not client_ip and ip_list:
                    client_ip = request.client.host
            else:
                client_ip = request.client.host
        # IPアドレスの形式であるかをチェックする
        try:
            # IPv4アドレスの形式であるかをチェックする
            return IPv4Address(client_ip).exploded
        except (ValidationError, ValueError):
            # IPv6アドレスの形式であるかをチェックする
            return IPv6Address(client_ip).exploded
    except Exception:
        return ""


def is_whitelist_ip(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    client_ip: str = Depends(get_client_ip),
) -> Optional[str]:
    """ """
    """
    FastAPI dependency that checks the client's IP address against a whitelist of allowed IP addresses
    """
    whitelist_ips = crud.whitelist_ip.get_multi_by_company_id(
        db, company_id=current_user.company_id
    )
    # ホワイトリスト登録されたIPアドレスがない場合は、全てのIPアドレスを許可する
    # ホワイトリスト登録されたIPアドレスがある場合は、ホワイトリストに登録されたIPアドレスのみ許可する
    if len(whitelist_ips) == 0 or any(
        [client_ip == whitelist_ip.ip_address for whitelist_ip in whitelist_ips]
    ):
        return client_ip
    else:
        raise HTTPException(status_code=403, detail=Translator.t('messages.not_allowed_ip') + client_ip)

def is_whitelist_ip_return_user(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    client_ip: str = Depends(get_client_ip),
) -> Optional[models.User]:
    """ """
    """
    FastAPI dependency that checks the client's IP address against a whitelist of allowed IP addresses
    """
    whitelist_ips = crud.whitelist_ip.get_multi_by_company_id(
        db, company_id=current_user.company_id
    )
    # ホワイトリスト登録されたIPアドレスがない場合は、全てのIPアドレスを許可する
    # ホワイトリスト登録されたIPアドレスがある場合は、ホワイトリストに登録されたIPアドレスのみ許可する
    if len(whitelist_ips) == 0 or any(
        [client_ip == whitelist_ip.ip_address for whitelist_ip in whitelist_ips]
    ):
        return current_user
    else:
        raise HTTPException(status_code=403, detail=Translator.t('messages.not_allowed_ip') + client_ip)


def is_user_editor_or_more(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if current_user.role_id not in RoleId.get_user_editer_or_more():
        raise HTTPException(status_code=403, detail=Translator.t('messages.unauthorized_role'))
    return current_user


def is_user_admin(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if current_user.role_id not in RoleId.get_user_admin():
        raise HTTPException(status_code=403, detail=Translator.t('messages.unauthorized_role'))
    return current_user


def has_allowed_ip_address_create_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "ALLOWED_IP_ADDRESS_CREATE"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_allowed_ip_address_delete_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "ALLOWED_IP_ADDRESS_DELETE"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_check_list_create_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = Permission.CHECK_LIST_CREATE.value
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_check_list_delete_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = Permission.CHECK_LIST_DELETE.value
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_check_list_edit_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = Permission.CHECK_LIST_EDIT.value
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_check_list_export_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = Permission.CHECK_LIST_EXPORT.value
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_check_list_read_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = Permission.CHECK_LIST_READ.value
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_check_list_request_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = Permission.CHECK_LIST_REQUEST.value
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_company_delete_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "COMPANY_DELETE"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_company_edit_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "COMPANY_EDIT"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_create_simple_download_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "CREATE_SIMPLE_DOWNLOAD"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_department_create_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "DEPARTMENT_CREATE"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_department_delete_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "DEPARTMENT_DELETE"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_department_edit_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "DEPARTMENT_EDIT"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_sds_delete_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "SDS_DELETE"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_own_department_sds_edit_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = Permission.SDS_EDIT_OWN_DEPARTMENT.value
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_sds_export_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "SDS_EXPORT"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_sds_read_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "SDS_READ"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_own_department_sds_request_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = Permission.SDS_EDIT_OWN_DEPARTMENT.value
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_sds_upload_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "SDS_UPLOAD"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_sds_download_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "SDS_DOWNLOAD"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_tag_create_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "TAG_CREATE"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_tag_delete_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "TAG_DELETE"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_tag_edit_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "TAG_EDIT"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_user_edit_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = Permission.USER_EDIT.value
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_user_delete_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "USER_DELETE"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_user_invite_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permission = "USER_INVITE"
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and "ALL_PRIVILEGES" not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return current_user


def has_user_csv_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    permissions = [p.id for p in current_user.role.permissions]
    if ((Permission.USER_INVITE.value not in permissions or Permission.USER_EDIT.value not in permissions)
        and Permission.ALL_PRIVILEGES.value not in permissions):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=Translator.t('messages.unauthorized_role'),
        )
    return True

def has_user_read_2fa_info_permission(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    ) -> bool:
    permission = Permission.USER_READ_2FA_INFO.value
    permissions = [p.id for p in current_user.role.permissions]
    if permission not in permissions and Permission.ALL_PRIVILEGES.value not in permissions:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not Authorized Role",
        )
    return True


def is_active_user_permission_feature(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    company = crud.company.get_by_uuid(
        db=db,
        uuid=current_user.company_id,
    )
    active_feature_ids = [feature.id for feature in company.active_features]
    return CompanyFeatureId.MANAGE_USER_PERMISSION.value in active_feature_ids


def is_active_ip_address_feature(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    company = crud.company.get_by_uuid(
        db=db,
        uuid=current_user.company_id,
    )
    active_feature_ids = [feature.id for feature in company.active_features]
    return CompanyFeatureId.MANAGE_IP_ADDRESS.value in active_feature_ids


def is_active_create_checklist_feature(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    company = crud.company.get_by_uuid(
        db=db,
        uuid=current_user.company_id,
    )
    active_feature_ids = [feature.id for feature in company.active_features]
    return CompanyFeatureId.CREATE_CHECKLIST.value in active_feature_ids


def is_active_user_search_criteria_feature(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    company = crud.company.get_by_uuid(
        db=db,
        uuid=current_user.company_id,
    )
    active_feature_ids = [feature.id for feature in company.active_features]
    return CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value in active_feature_ids


def is_active_sds_edit_history_feature(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> bool:
    company = crud.company.get_by_uuid(
        db=db,
        uuid=current_user.company_id,
    )
    active_feature_ids = [feature.id for feature in company.active_features]
    return CompanyFeatureId.MANAGE_SDS_EDIT_HISTORY.value in active_feature_ids
