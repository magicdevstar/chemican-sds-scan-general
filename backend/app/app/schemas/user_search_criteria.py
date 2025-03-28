from app.schemas import BaseSchema


class UserSearchCriteriaCreate(BaseSchema):
    user_id: str
    company_id: str
    name: str
    conditions: dict

class UserSearchCriteriaUpdate(BaseSchema):
    uuid: str
    user_id: str
    company_id: str
    name: str
    conditions: dict
