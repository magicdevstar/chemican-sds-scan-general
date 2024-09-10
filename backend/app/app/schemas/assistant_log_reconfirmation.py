from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema
from pydantic import ConfigDict


class AssistantLogReconfirmationBase(BaseSchema):
    id: int
    user_id: str
    sds_id: str
    comment: str
    deleted_at: Optional[datetime] = None


class AssistantLogReconfirmation(AssistantLogReconfirmationBase):
    pass


class AssistantLogReconfirmationInDBBase(AssistantLogReconfirmationBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributesributes=True)


class AssistantLogReconfirmation(AssistantLogReconfirmationInDBBase):
    pass
