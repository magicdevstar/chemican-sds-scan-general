from datetime import datetime
from typing import Any, Dict, List, Optional

from app.schemas.base import BaseSchema
from pydantic import ConfigDict


# Shared properties
class DynamicList(BaseSchema):
    name: str
    description: Optional[str] = None
    created_by: str
    query: Optional[str] = ""
    is_query_ready: bool = False
    suspended_at: Optional[datetime] = None
    highlight: Dict[str, Any] = {}
    company_id: str
    last_count: int = 0
    law_ids: Optional[List[int]] = None
    regulation_ids: Optional[List[int]] = None
    dbt_types: Optional[List[str]] = None
    link: Optional[str] = None
    pass


# Shared properties
class DynamicListResponse(BaseSchema):
    id: int
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None
    pass


# Properties to receive via API on creation
class DynamicListCreate(DynamicList):
    pass


# Properties to receive via API on update
class DynamicListUpdate(DynamicList):
    id: int


class DynamicListDelete(DynamicList):
    id: int
    deleted_at: datetime


class Company(BaseSchema):
    name: str
    model_config = ConfigDict(from_attributes=True)


class DynamicListInDBBase(DynamicList):
    id: int
    company: Company
    model_config = ConfigDict(from_attributes=True)


class DynamicListsWithTotal(BaseSchema):
    total: int
    items: list[DynamicListInDBBase]
    model_config = ConfigDict(from_attributes=True)
