from sqlalchemy import Column, Integer, Boolean, DateTime, String, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel

class SdsTag(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "assistant_sds_tag"

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(String, ForeignKey("company.uuid"))
    sds_id=Column(String, ForeignKey("sds.uuid"))
    tag_id=Column(String, ForeignKey("tag.id"))
    active=Column(Boolean, default=False)
