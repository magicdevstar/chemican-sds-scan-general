from typing import List, Optional

from pydantic import Field, ConfigDict
from pydantic.alias_generators import to_camel

from app.schemas import BaseSchema
from app.schemas.sanitized_form import SanitizedStr


class UserSearchCriteriaResponse(BaseSchema):
    uuid: str
    name: str
    criteria: dict

    model_config = ConfigDict(alias_generator=to_camel)


class UserSearchCriteriaDetail(BaseSchema):
    created_at_start_date: Optional[SanitizedStr] =Field(default="", alias="createdAtStartDate")
    created_at_end_date: Optional[SanitizedStr] = Field(default="", alias="createdAtEndDate")
    department_uuids: Optional[List[str]] = Field(default=[], alias="departmentUuids")
    dynamic_list_ids: Optional[List[int]] = Field(default=[], alias="dynamicListIds")
    is_latest_only: Optional[bool] = Field(default=False, alias="isLatestOnly")
    manufacturer_name: Optional[SanitizedStr] = Field(default="", alias="manufacturerName")
    product_code: Optional[SanitizedStr] = Field(default="", alias="productCode")
    product_name: Optional[SanitizedStr] = Field(default="", alias="productName")
    revised_at_start_date: Optional[SanitizedStr] = Field(default="", alias="revisedAtStartDate")
    revised_at_end_date: Optional[SanitizedStr] = Field(default="", alias="revisedAtEndDate")
    sds_name: Optional[SanitizedStr] = Field(default="", alias="sdsName")
    status_group_id: Optional[List[SanitizedStr]] = Field(default=[], alias="statusGroupId") # フロントエンドのi18nのkeyで渡される
    tag_ids: Optional[List[int]] = Field(default=[], alias="tagIds")
    assignee_users: Optional[List[str]] = Field(default=[], alias="assigneeUsers")


class UserSearchCriteriaCreateRequest(BaseSchema):
    name: str = Field(..., min_length=1, max_length=48)
    criteria: UserSearchCriteriaDetail


class UserSearchCriteriaUpdateRequest(BaseSchema):
    name: str = Field(..., min_length=1, max_length=48)


class UserSearchCriteriaCreate(BaseSchema):
    user_id: str
    company_id: str
    name: str
    criteria: dict


class UserSearchCriteriaUpdate(BaseSchema):
    uuid: str
    user_id: str
    company_id: str
    name: str
