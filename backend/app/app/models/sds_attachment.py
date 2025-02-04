from sqlalchemy import Column, Integer, Boolean, DateTime, String, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel

class SdsAttachment(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_attachment"

    uuid = Column(String, primary_key=True, index=True)
    sds_id = Column(String, ForeignKey('sds.uuid'))
    name = Column(String, nullable=False)
    mime_type = Column(String, nullable=False)
    deleted_at = Column(DateTime, default=None, nullable=True)

    sds = relationship("Sds", back_populates="attachments")