import uuid
from typing import Any, List

from fastapi import APIRouter, Body, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.constant.regex import PHONE_NUMBER_PATTERN, POSITION_PATTERN
from app.plugin.cloud_logger import CloudLogger
from app.utils.regex import disallow_characters

router = APIRouter()
cloud_logger = CloudLogger()


@router.put("/me", response_model=schemas.user.UserResponse)
def update_user_me(
    *,
    db: Session = Depends(deps.get_db),
    password: str = Body(None),
    first_name: str = Body(
        None, min_length=1, pattern=disallow_characters([","])),
    last_name: str = Body(None, min_length=1,
                          pattern=disallow_characters([","])),
    middle_name: str = Body(None, pattern=disallow_characters([","])),
    email: EmailStr = Body(None),
    departments: List[str] = Body([]),
    position: str = Body(default="", pattern=POSITION_PATTERN),
    phone: str = Body(default="", pattern=PHONE_NUMBER_PATTERN),
    is_subscribe: bool = Body(None),
    is_tfa: bool = Body(None),
    is_authenticator: bool = Body(None),
    is_sms: bool = Body(None),
    is_email: bool = Body(None),
    tfa_secret: str = Body(None),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update own user.
    """
    try:
        current_user_data = jsonable_encoder(current_user)
        user_in = schemas.UserUpdate(**current_user_data)
        if password is not None:
            user_in.password = password
        if first_name is not None:
            user_in.first_name = first_name
        if last_name is not None:
            user_in.last_name = last_name
        if middle_name is not None:
            user_in.middle_name = middle_name
        if email is not None:
            user_in.email = email
        if position is not None:
            user_in.position = position
        if phone is not None:
            user_in.phone = phone
        if is_subscribe is not None:
            user_in.is_subscribe = is_subscribe
        if is_tfa is not None:
            user_in.is_tfa = is_tfa
        if is_authenticator is not None:
            user_in.is_authenticator = is_authenticator
        if is_sms is not None:
            user_in.is_sms = is_sms
        if is_email is not None:
            user_in.is_email = is_email
        if tfa_secret is not None:
            user_in.tfa_secret = tfa_secret

        company_departments = crud.department.get_by_company_id(
            db, company_id=current_user.company_id)
        company_department_id_set = {d.uuid for d in company_departments}
        for d_in in departments:
            if d_in not in company_department_id_set:
                return JSONResponse(
                    status_code=400,
                    content="Bad Request",
                )

        crud.department_user.update(db, user_id=current_user.uuid, list_obj_in=[schemas.department_user.DepartmentUserCreate(
            department_id=d,
            user_id=current_user.uuid
        ) for d in departments])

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
