from pydantic import ConfigDict, BaseModel
from datetime import datetime
from app.schemas.base import BaseSchema

class SdsProductCodeBase(BaseModel):
    product_code: str

class SdsProductCodeCreate(SdsProductCodeBase):
    uuid: str
    sds_id: str
    product_code: str

class SdsProductCodeUpdate(SdsProductCodeBase):
    pass

class SdsProductCodeInDBBase(SdsProductCodeBase):
    uuid: str
    product_code: str
    sds_id: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

class SdsProductCode(BaseSchema):
    uuid: str
    product_code: str
    sds_id: str