from typing import List

from app.schemas import BaseSchema

class UserSearchCriteriaResponse(BaseSchema):
    uuid: str
    name: str
    criteria: dict


class UserSearchCriteriaDetail(BaseSchema):
    createdAtStartDate: str
    createdAtEndDate: str
    departmentUuids: List[str]
    dynamicListIds: List[int]
    isLatestOnly: bool
    manufacturerName: str
    productCode: str
    productName: str
    revisedAtStartDate: str
    revisedAtEndDate: str
    sdsName: str
    statusGroupId: List[str] # フロントエンドのi18nのkeyで渡される
    tagIds: List[int]
    uploadUsers: List[str]


class UserSearchCriteriaCreateRequest(BaseSchema):
    name: str
    criteria: UserSearchCriteriaDetail


class UserSearchCriteriaUpdateRequest(BaseSchema):
    name: str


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
