from sqlalchemy import Column, Integer, Boolean, DateTime, String, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel

class SdsTag(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "assistant_sds_tag"

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(String, ForeignKey("company.uuid"), nullable=False)
    sds_id=Column(String, ForeignKey("sds.uuid"), nullable=False)
    tag_id=Column(Integer, ForeignKey("tag.id"), nullable=False)
    tag_name=Column(String, ForeignKey("tag.name"), nullable=False)
    active=Column(Boolean, default=False)
