from datetime import datetime
from typing import Optional
from app.schemas.base import BaseSchema


class SdsExportQueryBase(BaseSchema):
    id: int
    company_id: Optional[str] = None
    file_format: str
    export_format: Optional[str] = None
    sort: str
    query: str
    is_dynamic_sql: bool
    deleted_at: Optional[datetime] = None


class SdsExportQueryCreate(SdsExportQueryBase):
    id: Optional[int] = None


class SdsExportQueryInDBBase(SdsExportQueryBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True
