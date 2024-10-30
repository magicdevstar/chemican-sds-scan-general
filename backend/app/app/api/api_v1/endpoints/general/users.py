import re
from typing import Any, List

from fastapi import APIRouter, Depends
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

router = APIRouter()
cloud_logger = CloudLogger()

class UpdateUserMeBody(BaseModel):
    first_name: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    last_name: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    middle_name: str = Field(pattern=disallow_characters([","]))
    email: EmailStr = Field(...)
    departments: List[str] = Field(default=[])
    position: str = Field(pattern=POSITION_PATTERN)
    phone: str = Field(pattern=PHONE_NUMBER_PATTERN)

    @field_validator("email")
    def email_validator(cls, value):
        regex = re.compile(NOT_FREE_DOMAIN_EMAIL)
        if not regex.match(value):
            raise ValueError("invalid email")
        value = excape_html(value)
        return value

    @field_validator("first_name")
    def first_name_validator(cls, value):
        value = escape_html(value)
        return value

    @field_validator("last_name")
    def first_name_validator(cls, value):
        value = escape_html(value)
        return value

    @field_validator("middle_name")
    def first_name_validator(cls, value):
        value = escape_html(value)
        return value

    @field_validator("middle_name")
    def first_name_validator(cls, value):
        value = escape_html(value)
        return value

    @field_validator("middle_name")
    def first_name_validator(cls, value):
        value = escape_html(value)
        return value

    @field_validator("position")
    def first_name_validator(cls, value):
        value = escape_html(value)
        return value

    @field_validator("phone")
    def first_name_validator(cls, value):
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
        current_user_data = jsonable_encoder(current_user)

        user_in = schemas.UserUpdate(**current_user_data)
        user_in.first_name = body.first_name
        user_in.last_name = body.last_name
        user_in.middle_name = body.middle_name
        user_in.email = body.email
        user_in.position = body.position
        user_in.phone = body.phone

        company_departments = crud.department.get_by_company_id(
            db, company_id=current_user.company_id)
        company_department_id_set = {d.uuid for d in company_departments}
        for d_in in body.departments:
            if d_in not in company_department_id_set:
                return JSONResponse(
                    status_code=400,
                    content="Bad Request",
                )

        crud.department_user.update(db, user_id=current_user.uuid, list_obj_in=[schemas.department_user.DepartmentUserCreate(
            department_id=d,
            user_id=current_user.uuid
        ) for d in body.departments])

        user = crud.user.update(db, db_obj=current_user, obj_in=user_in)

        db.commit()

        return user

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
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
            content="Bad Request",
        )
