from datetime import datetime
from typing import Optional
from app.schemas.base import BaseSchema


class CompanyPeriodicExportLogBase(BaseSchema):
    id: int
    company_periodic_export_setting_id: int
    company_id: str
    user_id: str
    execute_at: Optional[datetime] = None
    error: Optional[str]
    deleted_at: Optional[datetime] = None


class CompanyPeriodicExportLogCreate(CompanyPeriodicExportLogBase):
    id: Optional[int] = None


class CompanyPeriodicExportLogInDBBase(CompanyPeriodicExportLogBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True
