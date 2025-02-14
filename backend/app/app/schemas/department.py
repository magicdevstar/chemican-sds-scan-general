from datetime import datetime

from pydantic import Field
from typing import Optional

from app.schemas.base import BaseSchema
from app.utils.regex import disallow_characters


class DepartmentBase(BaseSchema):
    uuid: str
    company_id: str
    name: str = Field(..., min_length=1, pattern=disallow_characters([","]))
    deleted_at: Optional[datetime] = None


class DepartmentCreate(DepartmentBase):
    uuid: Optional[str] = None


class DepartmentUpdate(DepartmentBase):
    pass


class DepartmentResponse(DepartmentBase):
    company_id: Optional[str] = Field(exclude=True)
    deleted_at: Optional[datetime] = Field(exclude=True)
