from datetime import datetime
from typing import Optional
from app.schemas.base import BaseSchema


class CompanyCustomExportFormatBase(BaseSchema):
    id: int
    company_id: str
    file_format: str
    export_format: str
    sort: str
    custom_format_key: str
    deleted_at: Optional[datetime] = None


class CompanyCustomExportFormatCreate(CompanyCustomExportFormatBase):
    id: Optional[int] = None


class CompanyCustomExportFormatInDBBase(CompanyCustomExportFormatBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True
