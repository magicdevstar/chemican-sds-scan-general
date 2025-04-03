from datetime import datetime
from typing import List, Optional
from app.schemas.base import BaseSchema


class CompanyPeriodicExportSettingBase(BaseSchema):
    id: int
    company_id: str
    user_id: str
    name: str
    description: Optional[str] = None
    export_type: str
    export_file_format: str
    export_format: Optional[str] = None
    export_character_code: Optional[str] = None
    export_time: str
    export_frequency: str
    export_date_pattern: Optional[str] = None
    export_day_of_week: Optional[str] = None
    cc_user_ids: Optional[str] = None
    next_execute_at: Optional[datetime] = None
    last_execute_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class CompanyPeriodicExportSettingCreate(CompanyPeriodicExportSettingBase):
    id: Optional[int] = None


class CompanyPeriodicExportSettingUpdate(BaseSchema):
    name: str
    description: Optional[str]
    export_type: str
    export_file_format: str
    export_format: Optional[str]
    export_character_code: Optional[str]
    export_time: str
    export_frequency: str
    export_date_pattern: Optional[str]
    export_day_of_week: Optional[str]
    cc_user_ids: Optional[str]
    next_execute_at: Optional[datetime]
    deleted_at: Optional[datetime] = None


class UpdateNextExecuteAtCompanyPeriodicExportSetting(BaseSchema):
    next_execute_at: datetime
    last_execute_at: datetime


class CompanyPeriodicExportSettingInDBBase(CompanyPeriodicExportSettingBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


class GetCompanyPeriodicExportSettingResponse(BaseSchema):
    id: int
    name: str
    description: Optional[str]
    export_type: str
    export_file_format: str
    export_format: Optional[str]
    export_character_code: Optional[str]
    export_time: str
    export_frequency: str
    export_date_pattern: Optional[str]
    export_day_of_week: Optional[str]
    next_execute_at: Optional[datetime]
    last_execute_at: Optional[datetime]
    created_by: str
    created_user_id: str
    created_at: datetime
    enabled: bool


class CreateCompanyPeriodicExportSettingBody(BaseSchema):
    name: str
    description: Optional[str] = None
    export_type: str  # normal, custom
    export_file_format: str  # Excel, 標準CSV, 標準CREATE SIMPLE 製品DB CSV, etc...
    export_format: Optional[str] = None  # SDS単位, SumibeCustomCsv1, etc...
    export_character_code: Optional[str] = None # shift-jis, utf-8
    export_time: str
    export_frequency: str
    export_date_pattern: Optional[str] = None
    export_day_of_week: Optional[str] = None
    cc_user_ids: Optional[List[str]] = None


class UpdateCompanyPeriodicExportSettingBody(BaseSchema):
    name: str
    description: Optional[str] = None
    export_type: str
    export_file_format: str
    export_format: Optional[str] = None
    export_character_code: Optional[str] = None
    export_time: str
    export_frequency: str
    export_date_pattern: Optional[str] = None
    export_day_of_week: Optional[str] = None
    cc_user_ids: Optional[List[str]] = None


class GetCompanyPeriodicExportSettingDetailResponse(BaseSchema):
    id: int
    name: str
    description: Optional[str]
    export_type: str
    export_file_format: str
    export_format: Optional[str]
    export_character_code: Optional[str]
    export_time: str
    export_frequency: str
    export_date_pattern: Optional[str]
    export_day_of_week: Optional[str]
    created_by: str
    cc_user_ids: List[str]
