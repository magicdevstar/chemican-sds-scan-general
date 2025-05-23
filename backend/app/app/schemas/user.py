import re
from datetime import datetime

from phonenumbers import PhoneNumberFormat, format_number, parse
from pydantic import ConfigDict, EmailStr, Field, field_validator
from typing import List, Optional

from app.constant.enum import RoleId
from app.constant.regex import PHONE_NUMBER_PATTERN, POSITION_PATTERN
from app.constant.constant import AVAILABLE_LOCALES, DEFAULT_LOCALE
from app.schemas.base import BaseSchema
from app.schemas.department import DepartmentResponse
from app.schemas.sanitized_form import SanitizedEmailStr, SanitizedStr
from app.schemas.role import RoleResponse
from app.utils.regex import disallow_characters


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
    locale: str = Field(default=DEFAULT_LOCALE)

    @field_validator("locale")
    def validate_language_code(cls, value):
        return is_valid_language_code(value)

    @field_validator("email")
    def validate_email(cls, value):
        # カスタムのメールアドレス検証ロジックを追加
        if not is_valid_email(value):
            raise ValueError("Invalid email address")
        return value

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


def is_valid_language_code(value):
    allowed_values = AVAILABLE_LOCALES
    if value not in allowed_values:
        raise ValueError(f"Invalid locale. Allowed values: {allowed_values}")
    return value


# Shared properties
class UserResponse(UserBase):
    uuid: str
    company_id: str
    departments: List[DepartmentResponse]
    role: Optional[RoleResponse] = None
    is_active: bool
    is_subscribe: bool
    tfa_phone_number: Optional[str] = Field(default=None)
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


class UserResponseWithTfaInfo(UserResponse):
    totp_enabled: Optional[bool] = None
    sms_code_enabled: Optional[bool] = None
    two_factor_enabled: Optional[bool] = None
    backup_code_enabled: Optional[bool] = None


class UserSimpleResponse(BaseSchema):
    uuid: str
    first_name: str
    middle_name: str
    last_name: str
    departments: List[DepartmentResponse] = []


class UserRequest(BaseSchema):
    email: SanitizedEmailStr
    first_name: SanitizedStr = Field(..., min_length=1,
                                     pattern=disallow_characters([","]))
    last_name: SanitizedStr = Field(..., min_length=1,
                                    pattern=disallow_characters([","]))
    middle_name: SanitizedStr = Field(..., pattern=disallow_characters([","]))
    position: Optional[SanitizedStr] = Field("", pattern=POSITION_PATTERN)
    phone: Optional[SanitizedStr] = Field("")
    role_id: int
    deleted_at: Optional[datetime] = None
    locale: str = Field(default=DEFAULT_LOCALE)

    @field_validator("locale")
    def validate_language_code(cls, value):
        return is_valid_language_code(value)

    @field_validator("phone")
    def validate_and_transform_phone(cls, input_value):
        try:
            output_value = format_number(
                parse(input_value, "JP"), PhoneNumberFormat.E164) if input_value else ""
            if not re.match(PHONE_NUMBER_PATTERN, output_value):
                raise ValueError("Invalid phone number")
            return output_value
        except Exception:
            raise ValueError("Invalid phone number")

    @field_validator("locale")
    def validate_language_code(cls, value):
        return is_valid_language_code(value)


# Properties to receive via API on creation
class UserCreate(UserRequest):
    uuid: str
    password: str
    company_id: str
    is_subscribe: bool = True
    is_active: bool


class UserUpdate(UserRequest):
    uuid: str
    company_id: str
    is_active: bool
    is_subscribe: bool
    tfa_phone_number: Optional[str] = None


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


class UserLanguageUpdate(BaseSchema):
    locale: str = Field(...)

    @field_validator("locale")
    def validate_language_code(cls, value):
        return is_valid_language_code(value)
