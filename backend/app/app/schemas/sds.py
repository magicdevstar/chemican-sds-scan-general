from datetime import date, datetime
from typing import List, Optional, Literal, Dict

from app.schemas import DepartmentResponse
from app.schemas.base import BaseSchema
from app.schemas.sds_product import (SdsProductBase, SdsProductCreate,
                                     SdsProductResponse, SdsProductUpdate)
from app.schemas.sds_section8 import (SdsSection8Base, SdsSection8Create,
                                      SdsSection8Response, SdsSection8Update)
from app.schemas.sds_section14 import (SdsSection14Base, SdsSection14Create,
                                       SdsSection14Response,
                                       SdsSection14Update)
from app.schemas.sds_type import (SdsTypeBase, SdsTypeCreate, SdsTypeResponse,
                                  SdsTypeUpdate)
from pydantic import ConfigDict, Field

from .tag import TagBase, TagWithSds
from app.constant.enum import StatusId


# Shared properties
class SdsBase(BaseSchema):
    name: str
    updated_by: Optional[str] = None
    note: str
    admin_note: str
    status_id: int
    sds_products: List[SdsProductBase]
    sds_section8_list: List[SdsSection8Base]
    sds_section14: SdsSection14Base
    sds_type: Optional[SdsTypeBase] = None
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    supplier_confirmed_at: Optional[date] = None
    deleted_at: Optional[datetime] = None
    assessed_at: Optional[date] = None
    tag_ids: Optional[List[int]] = Field(
        default=[], description="List of tag IDs associated with the SDS")


class SameNameSdsInfo(BaseSchema):
    uuid: str
    revised_at: date
    name: str

# Shared properties


class SdsResponse(SdsBase):
    id: int
    uuid: str
    company_id: str
    timestamp: int
    created_by: Optional[str] = None
    replaced_name: str
    sds_products: List[SdsProductResponse]
    sds_section8_list: List[SdsSection8Response]
    sds_section14: SdsSection14Response
    sds_type: Optional[SdsTypeResponse] = None
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None
    tags: List[TagBase] = Field(
        default=[], description="Tags associated with the SDS")

    same_name_sds_info: List[SameNameSdsInfo] = Field(
        default_factory=list, description="List of SDS info with the same name"
    )
    model_config = ConfigDict(from_attributes=True)


# Properties to receive via API on creation
class SdsCreateFromAI(BaseSchema):
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    pass


# Properties to receive via API on creation
class SdsCreate(SdsBase):
    uuid: str
    created_by: str
    replaced_name: str
    company_id: str
    timestamp: int
    sds_products: List[SdsProductCreate]
    sds_section8_list: List[SdsSection8Create]
    sds_section14: SdsSection14Create
    sds_type: Optional[SdsTypeCreate] = None
    id: Optional[int] = None
    deleted_at: Optional[datetime] = None
    pass

class SdsCreateWithOrWithoutProduct(SdsCreate):
    sds_products: Optional[List[SdsProductCreate]] = []
    pass



# Properties to receive via API on update
class SdsUpdate(SdsBase):
    id: Optional[int] = None
    sds_products: List[SdsProductUpdate]
    sds_section8_list: List[SdsSection8Update]
    sds_section14: SdsSection14Update
    sds_type: Optional[SdsTypeUpdate] = None
    deleted_at: Optional[datetime] = None
    pass


# Properties to receive via API on update
class SdsDelete(BaseSchema):
    deleted_at: Optional[datetime] = None
    pass


class SdsUpdateStatusId(BaseSchema):
    status_id: int
    pass


class SdsFile(BaseSchema):
    sds_uuid: str
    filename: str
    replaced_name: str
    upload_filename: str
    timestamp: int
    gcs_signed_url: Optional[str] = None
    note: Optional[str] = None


class SdsFileWithTag(SdsFile):
    tags: Optional[List[TagWithSds]] = None


class SdsReanalysis(BaseSchema):
    comment: str


class SdsProductForUser(BaseSchema):
    name: str


class CreatedUser(BaseSchema):
    first_name: str
    middle_name: str
    last_name: str
    departments: List[DepartmentResponse] = []
    model_config = ConfigDict(from_attributes=True)


class Tag(BaseSchema):
    id: int
    name: str
    company_id: str
    color: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)


class DynamicListResult(BaseSchema):
    id: int
    dynamic_list_id: int
    sds_id: str
    company_id: str
    user_id: Optional[str] = None
    source: Optional[int] = None
    cause: Optional[str] = None
    note: Optional[str] = None
    model_config = ConfigDict(from_attributesributesributes=True)


class SdsForUser(BaseSchema):
    uuid: str
    name: str
    replaced_name: str
    timestamp: int
    company_id: str
    departments: List[DepartmentResponse]
    tags: Optional[List[Tag]] = None
    created_user: Optional[CreatedUser] = None
    dynamic_list_result: Optional[List[DynamicListResult]] = None
    updated_by: Optional[str] = None
    note: str
    status_id: int
    sds_products: List[SdsProductForUser]
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    created_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)


class SdsFilters(BaseSchema):
    created_at_end_date: str = ""
    created_at_start_date: str = ""
    department_id_list: list[str] = []
    keyword_list: List[str] = []
    is_latest_only: bool = False
    product_name: str = ""
    revised_at_end_date: str = ""
    revised_at_start_date: str = ""
    sds_name: str = ""
    status_id_list: list[int] = StatusId.to_list()
    tag_id_list: list[int] = []
    user_id_list: list[str] = []


class SdsAttributeIncludes(BaseSchema):
    has_product: Optional[bool] = None
    has_section1: Optional[bool] = None
    has_section2: Optional[bool] = None
    has_section3: Optional[bool] = None
    has_section8: Optional[bool] = None
    has_section8_acgih: Optional[bool] = None
    has_section8_jsoh: Optional[bool] = None
    has_section8_dnel_dmel: Optional[bool] = None
    has_section9: Optional[bool] = None
    has_section14: Optional[bool] = None
    has_section15: Optional[bool] = None
    has_assistant_log: Optional[bool] = None
    has_assistant_log_cannot_analysis: Optional[bool] = None
    has_assistant_log_reconfirmation: Optional[bool] = None
    has_assistant_log_cross_check: Optional[bool] = None
    has_user_reanalysis_comment: Optional[bool] = None
    has_sds_type: Optional[bool] = None
