from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema
from pydantic import ConfigDict


# Shared properties
class UserReanalysisCommentBase(BaseSchema):
    user_id: str
    sds_id: str
    comment: str


# Properties to receive via API on creation
class UserReanalysisCommentCreate(UserReanalysisCommentBase):
    pass


class UserInDB(BaseSchema):
    first_name: str
    last_name: str
    middle_name: str
    model_config = ConfigDict(from_attributes=True)


class UserReanalysisCommentInDB(UserReanalysisCommentBase):
    id: int
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]
    user: UserInDB
    model_config = ConfigDict(from_attributesributes=True)
