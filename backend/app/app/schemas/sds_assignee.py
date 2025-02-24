from app.schemas import BaseSchema


class SdsAssigneeCreate(BaseSchema):
    sds_id: str
    user_id: str
