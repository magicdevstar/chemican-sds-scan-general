from datetime import datetime
from typing import Optional, List

from app.schemas.base import BaseSchema

from app.constant.enum import PlanId, AttachmentLimitId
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


class CompanyInDBBase(CompanyBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)


# Additional properties to return via API
class Company(CompanyInDBBase):
    pass
