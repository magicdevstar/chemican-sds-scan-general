from datetime import datetime
from typing import Optional, List

from app.schemas.base import BaseSchema

from app.constant.enum import PlanId, AttachmentLimitId, StatusId
from app.schemas.user import UserCreate, UserResponse, UserUpdate
from pydantic import ConfigDict


class CompanyFeature(BaseSchema):
    id: str
    name: str


# Shared properties
class CompanyBase(BaseSchema):
    uuid: Optional[str] = None
    name: Optional[str] = ""
    phone: Optional[str] = ""
    customer_id: Optional[str] = ""
    active_features: Optional[List[CompanyFeature]] = None
    subscription_id: str
    plan_id: Optional[int] = PlanId.FREE
    attachment_limit_id: Optional[int] = AttachmentLimitId.LIMIT_1
    next_paid_at: Optional[datetime] = None
    sds_expiration_years: Optional[int] = None
    subscribed_at: Optional[datetime] = None
    renewed_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


# Shared properties
class CompanyResponse(BaseSchema):
    uuid: str
    name: str
    phone: str
    customer_id: Optional[str] = ""
    subscription_id: str
    plan_id: int
    next_paid_at: Optional[datetime] = None
    subscribed_at: Optional[datetime] = None
    renewed_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
    users: Optional[List[UserResponse]] = None


# Properties to receive via API on creation
class CompanyCreate(CompanyBase):
    name: Optional[str] = ""
    phone: Optional[str] = ""
    customer_id: Optional[str] = ""
    subscription_id: str
    plan_id: Optional[int] = PlanId.FREE
    next_paid_at: Optional[datetime] = None
    subscribed_at: Optional[datetime] = None
    renewed_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
    users: Optional[List[UserCreate]] = None


# Properties to receive via API on update
class CompanyUpdate(CompanyBase):
    uuid: str
    name: str
    phone: str
    customer_id: str
    subscription_id: str
    plan_id: int
    next_paid_at: Optional[datetime] = None
    subscribed_at: Optional[datetime] = None
    renewed_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
    users: Optional[List[UserUpdate]] = None


# Properties to receive via API on settings update
class CompanySettingsUpdate(BaseSchema):
    sds_expiration_years: int


class CompanyInDBBase(CompanyBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)


# Additional properties to return via API
class Company(CompanyInDBBase):
    pass


class ExportCompanySdsesBody(BaseSchema):
    export_type: str  # エクスポート種別。「normal」か「custom」
    file_format: str  # ファイル形式
    export_format: Optional[str] = None  # エクスポート形式
    character_code: Optional[str] = (
        None  # エクスポート文字コード。「shift-jis」か「utf-8」
    )
    sds_uuid_list: Optional[List[str]] = None  # エクスポート対象SDSのUUID一覧

    # Filter
    keyword_list: Optional[List[str]] = []
    sds_name: Optional[str] = ""
    product_name: Optional[str] = ""
    product_code: Optional[str] = ""
    manufacturer_name: Optional[str] = ""
    revised_at_start_date: Optional[str] = ""
    revised_at_end_date: Optional[str] = ""
    created_at_start_date: Optional[str] = ""
    created_at_end_date: Optional[str] = ""
    status_id_list: Optional[List[int]] = [StatusId.SECOND_CHECK_DONE]
    user_id_list: Optional[List[str]] = []
    department_id_list: Optional[List[str]] = []
    tag_id_list: Optional[List[int]] = []
    dynamic_list_id_list: Optional[List[int]] = []
    is_latest_only: Optional[bool] = False
