import os
from datetime import timedelta
from datetime import datetime, timedelta
from typing import Any

from app import crud, schemas
from app.api import deps
from app.constant.constant import (ACCESS_TOKEN_EXPIRE_MINUTES,
                                   LIMITED_LOGIN_WEEKS)
from app.constant.enum import BlockType
from app.constant.regex import NOT_FREE_DOMAIN_EMAIL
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
from app.utils.email_templates import generate_password_reset_email_content
import firebase_admin
from firebase_admin import auth, credentials

cred = credentials.Certificate(os.environ["FIREBASE_CREDENTIALS"])
firebase_admin.initialize_app(cred)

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
                "detail": "ログインに失敗しました。メールアドレスまたはパスワードを再度ご確認ください。",
            })
        elif not user.is_active:
            return JSONResponse(status_code=400, content={"detail": "アカウント登録が未完了であるためログインができません。「[ケミカン]アカウントの登録完了をお願いします」というメールを開き、アカウント登録を完了してください。"})
        elif user.tfa_phone_number:
            # Generate a JwT token containing the user's UUID.
            tfa_token = generate_jwt_token(
                uuid=user.uuid,
                delta=timedelta(minutes=5 * 60),
                token_type="tfa",
            )
            return {
                "is_tfa": True,
                "tfa_phone_number": user.tfa_phone_number,
                "tfa_token": tfa_token,
            }

        if user.blocked is not None:
            if user.blocked.block_type == BlockType.FORCE_LOGOUT:
                crud.blocked_user.delete_by_user_id(db, user_id=user.uuid)

        db.commit()

        access_token = generate_jwt_token(
            uuid=user.uuid,
            delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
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
            uuid=user.uuid,
            delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
        )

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
                status_code=400,
                content="Bad Request",
            )
        password_reset_token = generate_jwt_token(
            uuid=user.uuid,
            delta=timedelta(
                days=0, hours=0, minutes=settings.EMAIL_RESET_TOKEN_EXPIRE_MINUTES)
        )

        email_content = generate_password_reset_email_content(
            user_name=user.last_name,
            reset_token=password_reset_token,
            origin_url=settings.ORIGIN_URL,
        )

        send_email(
            toList=[email],
            subject=f"[ケミカン]パスワードのリセット - {user.last_name}様",
            mime_type="html",
            content=email_content,
        )

        res = jsonable_encoder({"msg": "success"})
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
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
            return JSONResponse(status_code=400, content="Invalid token")
        uuid = decrypted_token["sub"]
        user = crud.user.get_by_uuid(db, uuid=uuid)
        if not user:
            return JSONResponse(
                status_code=404,
                content="Bad Request",
            )

        elif not user.is_active:
            return JSONResponse(status_code=400, content="Inactive user")

        hashed_password = get_password_hash(new_password)
        user.hashed_password = hashed_password
        db.add(user)
        db.commit()

        return {"msg": "Password updated successfully"}

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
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
                content="このユーザーは存在しません",
            )

        activation_token = generate_jwt_token(
            uuid=user.uuid, delta=timedelta(hours=24))
        send_email(
            toList=[body.email],
            subject=f"[ケミカン]アカウントの登録完了をお願いします - {user.last_name}様",
            mime_type="html",
            content=f"""
{user.last_name}様<br>
<br>
お世話になります。<br>
この度はケミカンにご登録いただきありがとうございます。<br>
以下のURLをクリックして、登録の完了をお願いいたします。<br>
<br>
{settings.ORIGIN_URL}/#/signup/activation?token={activation_token}<br>
<br>
URLの有効期限は24時間です。<br>
<br>
※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
<br>
ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
<br>
===================================<br>
株式会社ケミカン<br>
〒104-0045<br>
東京都中央区築地 3-7-1<br>
<br>
会社ウェブサイト： https://chemican.com/corporate<br>
ケミカンウェブサイト： https://chemican.com<br>
お問い合わせ： https://support.chemican.com/hc/ja/requests/new<br>
===================================<br>
""",
        )

        db.commit()

        return JSONResponse(content={})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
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
            return JSONResponse(content={"data": "トークン不一致です"}, status_code=401)

        days = int(LIMITED_LOGIN_WEEKS * 7 / 2)
        remaining_days = int(LIMITED_LOGIN_WEEKS * 7 - days)
        users = crud.user.get_inactive_users_of_exact_age(db, days=days)

        count = 0

        for user in users:
            activation_token = generate_jwt_token(
                uuid=user.uuid, delta=timedelta(hours=24))
            send_email(
                toList=[user.email],
                subject=f"[ケミカン]アカウントの登録完了をお願いします - {user.last_name}様",
                mime_type="html",
                content=f"""
{user.last_name}様<br>
<br>
お世話になります。<br>
この度はケミカンにご登録いただきありがとうございます。<br>
以下のURLをクリックして、登録の完了をお願いいたします。<br>
あと{remaining_days}日以内に完了しない場合、ログインができなくなります。
<br>
{settings.ORIGIN_URL}/#/signup/activation?token={activation_token}<br>
<br>
URLの有効期限は24時間です。<br>
<br>
※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
<br>
ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
<br>
===================================<br>
株式会社ケミカン<br>
〒104-0045<br>
東京都中央区築地 3-7-1<br>
<br>
会社ウェブサイト： https://chemican.com/corporate<br>
ケミカンウェブサイト： https://chemican.com<br>
お問い合わせ： https://support.chemican.com/hc/ja/requests/new<br>
===================================<br>"""
            )
            count += 1

        return JSONResponse(content={"data": f"{count}件のメールを送信しました"})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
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
            return JSONResponse(content={"data": "トークン不一致です"}, status_code=401)

        days = LIMITED_LOGIN_WEEKS * 7
        users = crud.user.get_inactive_users_older_than(db, days=days)

        count = 0

        for user in users:
            crud.user.delete(db, email=user.email)

            send_email(
                toList=[user.email],
                subject=f"[ケミカン]アカウントを削除しました - {user.last_name}様",
                mime_type="html",
                content=f"""
{user.last_name}様<br>
<br>
お世話になります。<br>
この度はケミカンにご登録いただきありがとうございました。<br>
{days}日以内に登録が完了しなかったため、アカウントを削除いたしました。<br>
<br>
再度ご利用いただく場合は、ご自身で登録された場合は、以下のURLから新規登録してください。<br>
ご招待を受けて登録された場合は、招待者へ再度招待頂く様にご依頼ください。<br>
{settings.ORIGIN_URL}/#/signup
<br>
※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
<br>
ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
<br>
===================================<br>
株式会社ケミカン<br>
〒104-0045<br>
東京都中央区築地 3-7-1<br>
<br>
会社ウェブサイト： https://chemican.com/corporate<br>
ケミカンウェブサイト： https://chemican.com<br>
お問い合わせ： https://support.chemican.com/hc/ja/requests/new<br>
===================================<br>"""
            )
            db.commit()
            count += 1

        return JSONResponse(content={"data": f"{count}件のユーザーを削除しました"})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
