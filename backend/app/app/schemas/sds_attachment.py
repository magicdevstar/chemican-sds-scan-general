from pydantic import ConfigDict, BaseModel
from datetime import datetime
from app.schemas.base import BaseSchema

class SdsAttachmentBase(BaseModel):
    name: str

class SdsAttachmentCreate(SdsAttachmentBase):
    sds_id: str

class SdsAttachmentUpdate(SdsAttachmentBase):
    pass

class SdsAttachmentInDBBase(SdsAttachmentBase):
    uuid: str
    sds_id: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

class SdsAttachment(BaseSchema):
    uuid: str
    sds_id: str
    name: str
    gcs_signed_url: str
    mime_type: str
