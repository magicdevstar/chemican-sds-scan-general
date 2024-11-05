import re
from datetime import datetime

from phonenumbers import PhoneNumberFormat, format_number, parse
from pydantic import ConfigDict, EmailStr, Field, field_validator, ValidationInfo
from typing import List, Optional

from app.constant.enum import RoleId
from app.constant.regex import PHONE_NUMBER_PATTERN, POSITION_PATTERN
from app.schemas.base import BaseSchema
from app.schemas.department import DepartmentResponse
from app.schemas.role import RoleResponse
from app.utils.regex import disallow_characters
from app.utils.sanatizer import escape_html


# Shared properties
class UserBase(BaseSchema):
    email: EmailStr
    first_name: str = Field(..., min_length=1,
                            pattern=disallow_characters([","]))
    last_name: str = Field(..., min_length=1,
                           pattern=disallow_characters([","]))
    middle_name: str = Field(..., pattern=disallow_characters([","]))
    position: Optional[str] = Field("", pattern=POSITION_PATTERN)
    phone: Optional[str] = Field("")
    role_id: int
    deleted_at: Optional[datetime] = None

    @field_validator("email")
    def validate_email(cls, value):
        value = escape_html(value)
        # カスタムのメールアドレス検証ロジックを追加
        if not is_valid_email(value):
            raise ValueError("Invalid email address")
        return value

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

    @field_validator("first_name")
    def first_name_validator(cls, value):
        return escape_html(value)

    @field_validator("role_id")
    def validate_role_id(cls, value):
        allowed_values = [role.value for role in RoleId]
        if value not in allowed_values:
            raise ValueError(
                f"Invalid role_id. Allowed values: {allowed_values}")
        return value


def is_valid_email(email):
    # ここにカスタムのメールアドレス検証ロジックを実装
    # 例えば、正規表現を使用して検証することができます
    email_regex = re.compile(r"[^@]+@[^@]+\.[^@]+")
    return bool(re.match(email_regex, email))


# Shared properties
class UserResponse(UserBase):
    uuid: str
    company_id: str
    departments: List[DepartmentResponse]
    role: Optional[RoleResponse] = None
    is_active: bool
    is_subscribe: bool
    is_tfa: bool
    is_authenticator: bool
    is_sms: bool
    is_email: bool
    tfa_secret: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


class UserRequest(UserBase):
    @field_validator("phone")
    def validate_and_transform_phone(cls, input_value):
        try:
            output_value = format_number(parse(input_value, "JP"), PhoneNumberFormat.E164) if input_value else ""
            if not re.match(PHONE_NUMBER_PATTERN, output_value):
                raise ValueError("Invalid phone number")
            return output_value
        except Exception:
            raise ValueError("Invalid phone number")


# Properties to receive via API on creation
class UserCreate(UserRequest):
    uuid: str
    password: str
    company_id: str
    is_active: bool
    deleted_at: Optional[datetime] = None


class UserUpdate(UserRequest):
    uuid: str
    company_id: str
    is_active: bool
    is_subscribe: bool
    is_tfa: bool
    is_authenticator: bool
    is_sms: bool
    is_email: bool
    tfa_secret: str
    deleted_at: Optional[datetime] = None


class UserUpdatePassword(BaseSchema):
    password: str


class UserDelete(UserBase):
    password: Optional[str] = None


class UserInDBBase(UserBase):
    id: Optional[int] = None
    created_at: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)


# Additional properties to return via API
class User(UserInDBBase):
    pass


# Additional properties stored in DB
class UserInDB(UserInDBBase):
    hashed_password: str
