import re
from typing import Any, List, Optional

from fastapi import APIRouter, Depends, Body
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic.networks import EmailStr
from pydantic import BaseModel, Field, field_validator
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.constant.regex import (NOT_FREE_DOMAIN_EMAIL, PHONE_NUMBER_PATTERN, POSITION_PATTERN)
from app.plugin.cloud_logger import CloudLogger
from app.utils.regex import disallow_characters
from app.utils.sanatizer import escape_html

router = APIRouter()
cloud_logger = CloudLogger()

class UpdateUserMeBody(BaseModel):
    first_name: Optional[str] = Field(None, min_length=1, pattern=disallow_characters([","]))
    last_name: Optional[str] = Field(None, min_length=1, pattern=disallow_characters([","]))
    middle_name: Optional[str] = Field(None, pattern=disallow_characters([","]))
    email: Optional[EmailStr] = Field(None)
    departments: Optional[List[str]] = Field(default=None)
    position: Optional[str] = Field(None, pattern=POSITION_PATTERN)
    phone: Optional[str] = Field(None, pattern=PHONE_NUMBER_PATTERN)
    is_subscribe: Optional[bool] = Field(None)
    is_tfa: Optional[bool] = Field(None)
    is_authenticator: Optional[bool] = Field(None)
    is_sms: Optional[bool] = Field(None)
    is_email: Optional[bool] = Field(None)
    tfa_phone_number: Optional[str] = Field(default=None, pattern=PHONE_NUMBER_PATTERN)
    tfa_secret: Optional[str] = Field(default=None)

    @field_validator("email")
    def email_validator(cls, value):
        regex = re.compile(NOT_FREE_DOMAIN_EMAIL)
        if not regex.match(value):
            raise ValueError("invalid email")
        value = escape_html(value)
        return value

    @field_validator("first_name")
    def first_name_validator(cls, value):
        value = escape_html(value)
        return value

    @field_validator("last_name")
    def last_name_validator(cls, value):
        value = escape_html(value)
        return value

    @field_validator("middle_name")
    def middle_name_validator(cls, value):
        value = escape_html(value)
        return value

    @field_validator("position")
    def position_validator(cls, value):
        value = escape_html(value)
        return value

    @field_validator("phone")
    def phone_validator(cls, value):
        value = escape_html(value)
        return value


@router.put("/me", response_model=schemas.user.UserResponse)
def update_user_me(
    *,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
    body: UpdateUserMeBody,
) -> Any:
    """
    Update own user.
    """
    try:
        # Prepare data for update, ignoring None values automatically
        update_data = {
            "first_name": body.first_name,
            "last_name": body.last_name,
            "middle_name": body.middle_name,
            "email": body.email,
            "position": body.position,
            "phone": body.phone,
            "is_subscribe": body.is_subscribe,
            "is_tfa": body.is_tfa,
            "is_authenticator": body.is_authenticator,
            "is_sms": body.is_sms,
            "is_email": body.is_email,
            "tfa_phone_number": body.tfa_phone_number,
            "tfa_secret": body.tfa_secret,
        }
        # Filter out keys with None values to avoid redundant updates
        update_data = {k: v for k, v in update_data.items() if v is not None}

        # Check for unique constraint violation on tfa_phone_number
        if "tfa_phone_number" in update_data:
            existing_user = (
                db.query(models.User)
                .filter(models.User.tfa_phone_number == update_data["tfa_phone_number"])
                .filter(models.User.uuid != current_user.uuid)  # Exclude current user
                .first()
            )
            if existing_user:
                return JSONResponse(
                    status_code=400, content={"detail": "こちらの電話番号は既に別のアカウントに紐づけられています。別の番号をご利用いただくか、既存のアカウントにログインしてください。"}
                )

        # Prepare the user update schema
        current_user_data = jsonable_encoder(current_user)
        user_in = schemas.UserUpdate(**{**current_user_data, **update_data})

        if body.departments is not None and current_user.company_id is not None:
            # Validate departments
            company_departments = crud.department.get_by_company_id(
                db, company_id=current_user.company_id
            )
            company_department_id_set = {d.uuid for d in company_departments}
            if any(d_in not in company_department_id_set for d_in in body.departments):
                return JSONResponse(status_code=400, content="Bad Request")

            # Update user departments
            crud.department_user.update(
                db,
                user_id=current_user.uuid,
                list_obj_in=[
                    schemas.department_user.DepartmentUserCreate(
                        department_id=d, user_id=current_user.uuid
                    )
                    for d in body.departments
                ],
            )

        # Update the user and commit the transaction
        user = crud.user.update(db, db_obj=current_user, obj_in=user_in)
        db.commit()

        return user

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request")


@router.get("/me", response_model=schemas.user.UserResponse)
def read_user_me(
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get current user.
    """
    try:
        return current_user

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
