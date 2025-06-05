import os
from datetime import timedelta
from datetime import datetime, timedelta
from typing import Any

from app import crud, schemas
from app.api import deps
from app.constant.constant import (ACCESS_TOKEN_EXPIRE_MINUTES,
                                   LIMITED_LOGIN_WEEKS, TFA_TOKEN_EXPIRE_MINUTES)
from app.constant.enum import BlockType, UsedTokenType
from app.core import security
from app.core.config import settings
from app.core.security import (generate_jwt_token, get_password_hash,
                               verify_jwt_token)
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from fastapi import APIRouter, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.security import (HTTPAuthorizationCredentials, HTTPBearer,
                              OAuth2PasswordRequestForm)
from jose import jwt
from pydantic import BaseModel, Field, validator, field_validator
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session
from app.utils.sanatizer import escape_html
import firebase_admin
from firebase_admin import auth, credentials
from app.api.api_v1.endpoints.general.signup import generate_password_by_spec
from app.schemas.user import UserUpdate

cred = credentials.Certificate(os.environ["FIREBASE_CREDENTIALS"])
firebase_admin.initialize_app(cred)

from app.utils.translator import Translator

router = APIRouter()
cloud_logger = CloudLogger()


class ActivationRemindEmail(schemas.base.BaseModel):
    data: str


class DeleteExpiredUnactivatedUsers(schemas.base.BaseModel):
    data: str


@router.post("/login/access-token", response_model=schemas.LoginResponse)
def login_access_token(
    db: Session = Depends(deps.get_db),
    form_data: OAuth2PasswordRequestForm = Depends(),
) -> Any:
    """
    OAuth2 compatible token login, get an access token for future requests
    """
    try:
        user = crud.user.authenticate(
            db, email=form_data.username, password=form_data.password
        )
        if not user:
            return JSONResponse(status_code=400, content={
                "detail": Translator.t('messages.login_failed_invalid_credentials'),
            })
        elif not user.is_active:
            return JSONResponse(status_code=400, content={"detail": "アカウント登録が未完了であるためログインができません。「[ケミカン]アカウントの登録完了をお願いします」というメールを開き、アカウント登録を完了してください。"})
        elif user.tfa_phone_number:
            # 発行済の tfa_token を削除してから再発行
            crud.used_user_token.delete_tfa_token_by_user_id(db, user_id=user.uuid)
            tfa_token = generate_jwt_token(
                db=db,
                user_uuid=user.uuid,
                company_id=user.company_id,
                used_token_type=UsedTokenType.TFA_TOKEN,
                delta=timedelta(minutes=TFA_TOKEN_EXPIRE_MINUTES),
                token_type="tfa",
            )
            db.commit()
            return {
                "is_tfa": True,
                "tfa_phone_number": user.tfa_phone_number,
                "tfa_token": tfa_token,
            }

        # TODO: 強制ログアウトは used_user_token で管理するため削除する
        if user.blocked is not None:
            if user.blocked.block_type == BlockType.FORCE_LOGOUT:
                crud.blocked_user.delete_by_user_id(db, user_id=user.uuid)

        access_token = generate_jwt_token(
            db=db,
            user_uuid=user.uuid,
            company_id=user.company_id,
            delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
        )

        db.commit()

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
        )


@router.post("/login/2fa-verify", response_model=schemas.LoginResponse)
def login_2fa_verify(
    body: schemas.Login2FaBody,
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Verify the second factor OTP to login the user
    """
    try:
        decrypted_token = jwt.decode(
            body.tfa_token,
            settings.SECRET_KEY,
            algorithms=["HS256"],
        )
        user = crud.user.get_by_uuid(db, uuid=decrypted_token["sub"])
        id_token = body.id_token
        if not user:
            return JSONResponse(
                status_code=400,
                content="Invalid token",
            )

        used_user_token = crud.used_user_token.get_by_id_and_user_id_and_type(
            db,
            id=decrypted_token["jti"],
            user_id=user.uuid,
            type=UsedTokenType.TFA_TOKEN.value
        )
        if not used_user_token:
            return JSONResponse(
                status_code=400,
                content="Invalid token",
            )


        # Verify the ID token via firebase
        decoded_token = auth.verify_id_token(id_token)
        if decoded_token["phone_number"] != user.tfa_phone_number:
            return JSONResponse(
                status_code=400,
                content="Invalid phone number",
            )

        # Delete the Firebase user (since we don't actually need it)
        try:
            auth.delete_user(decoded_token["uid"])
        except Exception as e:
            # Log the error but continue since it's not critical
            cloud_logger.log_exception(e)

        # After successful verification, create an access token and return it
        access_token = generate_jwt_token(
            db=db,
            user_uuid=user.uuid,
            company_id=user.company_id,
            delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
        )
        # 使用した tfa_token を削除
        crud.used_user_token.delete_by_id(db, id=used_user_token.id)

        db.commit()

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }
    except auth.InvalidIdTokenError as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Invalid ID token",
        )
    except auth.ExpiredIdTokenError as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Expired ID token",
        )


@router.post("/password-recovery/{email}", response_model=schemas.Msg)
def recover_password(email: str, db: Session = Depends(deps.get_db)) -> Any:
    try:
        user = crud.user.get_by_email(db, email=email)
        if not user:
            return JSONResponse(
                status_code=404,
                content=Translator.t('messages.login_failed_user_not_found'),
            )

        # 発行済のパスワードリセット用トークンを削除してから再発行
        crud.used_user_token.delete_password_reset_token_by_user_id(db, user_id=user.uuid)
        password_reset_token = generate_jwt_token(
            db=db,
            user_uuid=user.uuid,
            company_id=user.company_id,
            used_token_type=UsedTokenType.PASSWORD_RESET,
            delta=timedelta(
                days=0,
                hours=0,
                minutes=settings.EMAIL_RESET_TOKEN_EXPIRE_MINUTES
            ),
        )

        db.commit()

        send_email(
            toList=[email],
            subject=Translator.t('messages.password_reset_request').format(user.last_name),
            mime_type="html",
            content=Translator.t('messages.password_reset_email').format(user.last_name, settings.ORIGIN_URL, password_reset_token, settings.ORIGIN_URL)
        )

        res = jsonable_encoder({"msg": Translator.t('messages.success_message')})
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
        )

class PasswordSchema(BaseModel):  
    new_password: str = Field(...)
    token: str = Field(...)

    @field_validator("token")
    def first_name_validator(cls, value):
        return escape_html(value)

    @validator('new_password')  
    def password_complexity(cls, v):  
        if not (  
            any(c.islower() for c in v) and  # at least one lowercase letter  
            any(c.isupper() for c in v) and  # at least one uppercase letter  
            any(c.isdigit() for c in v) and   # at least one digit  
            any(c in '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~' for c in v)  # at least one special character  
        ):  
            raise ValueError('Password must contain at least one lowercase letter, one uppercase letter, one digit, and one special character.')  
        return v 

@router.post("/reset-password/", response_model=schemas.Msg)
def reset_password(
    body: PasswordSchema,
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Reset password
    """
    try:
        new_password = body.new_password  
        decrypted_token = verify_jwt_token(body.token)
        if not decrypted_token:
            return JSONResponse(status_code=400, content=Translator.t('messages.invalid_token'))
        uuid = decrypted_token["sub"]
        user = crud.user.get_by_uuid(db, uuid=uuid)
        if not user:
            return JSONResponse(
                status_code=404,
                content=Translator.t('messages.login_failed_user_not_found'),
            )

        elif not user.is_active:
            return JSONResponse(status_code=400, content=Translator.t('messages.inactive_user'))

        jti = decrypted_token["jti"]
        used_user_token = crud.used_user_token.get_by_id_and_user_id_and_type(
            db,
            id=jti,
            user_id=uuid,
            type=UsedTokenType.PASSWORD_RESET.value
        )
        if not used_user_token:
            return JSONResponse(
                status_code=400,
                content=Translator.t('messages.invalid_token'),
            )
        # 使用中のトークンを無効化(複数ブラウザでログインしている場合も強制ログアウトする）
        crud.used_user_token.delete_by_user_id(db, user_id=uuid)

        hashed_password = get_password_hash(new_password)
        user.hashed_password = hashed_password
        db.add(user)
        db.commit()

        return {"msg": Translator.t('messages.password_update_success')}

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
        )


class RegenerateActivationEmailBody(BaseModel):  
    email: str = Field(...)

@router.post("/activation/regeneration")
def regenerate_activation_email(
    *,
    db: Session = Depends(deps.get_db),
    body: RegenerateActivationEmailBody,
) -> Any:
    try:
        user = crud.user.get_by_email(db, email=body.email)
        if not user:
            return JSONResponse(
                status_code=400,
                content=Translator.t('messages.user_not_found'),
            )

        # Generate new password
        validated_password = generate_password_by_spec()

        # Update user's password
        obj_in_user = UserUpdate(
            uuid=user.uuid,
            first_name=user.first_name,
            last_name=user.last_name,
            middle_name=user.middle_name,
            email=user.email,
            company_id=user.company_id,
            is_active=user.is_active,
            role_id=user.role_id,
            position=user.position,
            phone=user.phone,
            is_subscribe=user.is_subscribe,
            tfa_phone_number=user.tfa_phone_number,
            password=validated_password,
        )
        user = crud.user.update(db, db_obj=user, obj_in=obj_in_user)

        # 発行済のアクティベーション用トークンを削除してから再発行
        crud.used_user_token.delete_activation_token_by_user_id(db, user_id=user.uuid)
        activation_token = generate_jwt_token(
            db=db,
            user_uuid=user.uuid,
            company_id=user.company_id,
            used_token_type=UsedTokenType.ACTIVATION.value,
            delta=timedelta(hours=24),
        )
        send_email(
            toList=[body.email],
            subject=Translator.t('messages.account_registration_incomplete').format(user.last_name),
            mime_type="html",
            content=Translator.t('messages.account_registration_activation_email').format(
                user.last_name, settings.ORIGIN_URL, activation_token, validated_password,
                settings.ORIGIN_URL, activation_token,
                "https://support.chemican.com/hc/ja/articles/10985213389839-%E3%83%AD%E3%82%B0%E3%82%A4%E3%83%B3%E6%99%82%E3%82%A8%E3%83%A9%E3%83%BC%E3%83%A1%E3%83%83%E3%82%BB%E3%83%BC%E3%82%B8%E4%B8%80%E8%A6%A7-%E5%AF%BE%E5%87%A6%E6%B3%95")
            )

        db.commit()

        return JSONResponse(content={})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
        )


@router.post("/activation/reminder", response_model=ActivationRemindEmail)
def activation_remind_email(
    *,
    authorization: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
    db: Session = Depends(deps.get_db),
) -> Any:
    try:
        access_payload = {
            "token_type": "access_token",
            "project": os.environ["PROJECT_NAME"],
        }
        access_token = jwt.encode(
            access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
        )

        if authorization.credentials != access_token:
            return JSONResponse(content={"data": Translator.t('messages.token_mismatch_error')}, status_code=401)

        days = int(LIMITED_LOGIN_WEEKS * 7 / 2)
        remaining_days = int(LIMITED_LOGIN_WEEKS * 7 - days)
        users = crud.user.get_inactive_users_of_exact_age(db, days=days)

        count = 0

        for user in users:
            # Generate new password
            validated_password = generate_password_by_spec()

            # Update user's password
            obj_in_user = UserUpdate(
                uuid=user.uuid,
                first_name=user.first_name,
                last_name=user.last_name,
                middle_name=user.middle_name,
                email=user.email,
                company_id=user.company_id,
                is_active=user.is_active,
                role_id=user.role_id,
                position=user.position,
                phone=user.phone,
                is_subscribe=user.is_subscribe,
                tfa_phone_number=user.tfa_phone_number,
                password=validated_password,
            )
            user = crud.user.update(db, db_obj=user, obj_in=obj_in_user)

            # 発行済みのアクティベーション用トークンを削除してから再発行
            crud.used_user_token.delete_activation_token_by_user_id(db, user_id=user.uuid)
            activation_token = generate_jwt_token(
                db=db,
                user_uuid=user.uuid,
                company_id=user.company_id,
                used_token_type=UsedTokenType.ACTIVATION.value,
                delta=timedelta(hours=24),
            )
            send_email(
                toList=[user.email],
                subject=Translator.t('messages.account_registration_incomplete'),
                mime_type="html",
                content=Translator.t('messages.account_registration_activation_email').format(
                    user.last_name, settings.ORIGIN_URL, activation_token, validated_password,
                    settings.ORIGIN_URL, activation_token,
                    "https://support.chemican.com/hc/ja/articles/10985213389839-%E3%83%AD%E3%82%B0%E3%82%A4%E3%83%B3%E6%99%82%E3%82%A8%E3%83%A9%E3%83%BC%E3%83%A1%E3%83%83%E3%82%BB%E3%83%BC%E3%82%B8%E4%B8%80%E8%A6%A7-%E5%AF%BE%E5%87%A6%E6%B3%95")
                )
            count += 1
        db.commit()

        return JSONResponse(content={"data": Translator.t('messages.emails_sent_count').format(count)})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
        )


@router.post("/delete/expired_unactivated_users", response_model=DeleteExpiredUnactivatedUsers)
def delete_expired_unactivated_users(
    *,
    authorization: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
    db: Session = Depends(deps.get_db),
) -> Any:
    try:
        access_payload = {
            "token_type": "access_token",
            "project": os.environ["PROJECT_NAME"],
        }
        access_token = jwt.encode(
            access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
        )

        if authorization.credentials != access_token:
            return JSONResponse(content={"data": Translator.t('messages.token_mismatch_error')}, status_code=401)

        days = LIMITED_LOGIN_WEEKS * 7
        users = crud.user.get_inactive_users_older_than(db, days=days)

        count = 0

        for user in users:
            crud.user.delete(db, email=user.email)

            send_email(
                toList=[user.email],
                subject=Translator.t('messages.account_deleted_notification').format(user.last_name),
                mime_type="html",
                content=Translator.t('messages.account_deleted_email').format(user.last_name, days, settings.ORIGIN_URL)
            )
            db.commit()
            count += 1

        return JSONResponse(content={"data": f"{count}件のユーザーを削除しました"})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
        )


class VerifyTokenBody(BaseModel):
    token: str = Field(...)

@router.post("/verify-token")
def verify_token(
    body: VerifyTokenBody,
    db: Session = Depends(deps.get_db),
) -> Any:
    try:
        decrypted_token = verify_jwt_token(body.token)
        if not decrypted_token:
            return JSONResponse(status_code=400, content=Translator.t('messages.invalid_token'))

        used_user_token = crud.used_user_token.get_for_verify(
            db,
            id=decrypted_token["jti"],
            user_id=decrypted_token["sub"]
        )
        if not used_user_token:
            return JSONResponse(status_code=400, content=Translator.t('messages.invalid_token'))

        return JSONResponse(status_code=200, content="")

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
        )


@router.post("/logout")
def logout(
    *,
    db: Session = Depends(deps.get_db),
    token: str = Depends(deps.reusable_oauth2)
):
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        token_data = schemas.TokenPayload(**payload)

        user = crud.user.get_by_uuid(db, uuid=token_data.sub)
        if not user:
            return JSONResponse(
                status_code=400,
                content=Translator.t('messages.bad_request'),
            )

        used_user_token = crud.used_user_token.get_by_id_and_user_id_and_type(
            db,
            id=token_data.jti,
            user_id=user.uuid,
            type=UsedTokenType.ACCESS_TOKEN.value
        )
        if not used_user_token:
            return JSONResponse(
                status_code=400,
                content=Translator.t('messages.bad_request'),
            )
        crud.used_user_token.delete_by_id(db, id=used_user_token.id)
        db.commit()
        return JSONResponse(
            status_code=200,
            content="",
        )
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content=Translator.t('messages.internal_server_error'),
        )
