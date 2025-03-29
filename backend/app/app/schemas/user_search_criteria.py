from app.schemas import BaseSchema

class UserSearchCriteriaResponse(BaseSchema):
    uuid: str
    name: str
    criteria: dict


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
    criteria: dict
