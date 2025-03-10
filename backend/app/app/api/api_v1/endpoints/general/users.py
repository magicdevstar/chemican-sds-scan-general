import re
from typing import Any, List, Optional

from fastapi import APIRouter, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic.networks import EmailStr
from pydantic import BaseModel, Field, field_validator
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.constant.regex import (PHONE_NUMBER_PATTERN, PHONE_NUMBER_PATTERN_REQUIRED, POSITION_PATTERN)
from app.plugin.cloud_logger import CloudLogger
from app.utils.regex import disallow_characters
from app.utils.sanatizer import escape_html
from app.utils.translator import Translator

router = APIRouter()
cloud_logger = CloudLogger()

class UpdateUserMeBody(BaseModel):
    first_name: Optional[str] = Field(None, min_length=1, pattern=disallow_characters([","]))
    last_name: Optional[str] = Field(None, min_length=1, pattern=disallow_characters([","]))
    middle_name: Optional[str] = Field(None, pattern=disallow_characters([","]))
    departments: Optional[List[str]] = Field(default=None)
    position: Optional[str] = Field(None, pattern=POSITION_PATTERN)
    phone: Optional[str] = Field(None, pattern=PHONE_NUMBER_PATTERN)
    is_subscribe: Optional[bool] = Field(None)
    tfa_phone_number: Optional[str] = Field(default=None, pattern=PHONE_NUMBER_PATTERN_REQUIRED)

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


@router.get("/me/language", response_model=dict)
def get_user_language(
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """Get current user's language preference."""
    try:
        return {
            "language_code": current_user.language_code,
            "allowed_values": ['ja-JP', 'en-US'],
        }
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t("messages.bad_request"),
        )


@router.put("/me/language")
def update_user_language(
    *,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
    body: schemas.user.UserLanguageUpdate,
) -> Any:
    """Update user's language preference."""
    try:
        current_user.language_code = body.language_code
        db.commit()
        return {
            "language_code": current_user.language_code,
            "allowed_values": ['ja-JP', 'en-US'],
        }
    except ValueError as e:
        return JSONResponse(status_code=400, content={"detail": str(e)})
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t("messages.bad_request"),
        )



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
        update_data = body.dict(exclude_unset=True)

        # Check for unique constraint violation on tfa_phone_number
        if "tfa_phone_number" in update_data and update_data["tfa_phone_number"] is not None:
            existing_user = (
                db.query(models.User)
                .filter(models.User.tfa_phone_number == update_data["tfa_phone_number"])
                .filter(models.User.uuid != current_user.uuid)  # Exclude current user
                .first()
            )
            if existing_user:
                return JSONResponse(
                    status_code=400,
                    content=Translator.t('messages.phone_already_used'),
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
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
        )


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
            content=Translator.t('messages.bad_request'),
        )
