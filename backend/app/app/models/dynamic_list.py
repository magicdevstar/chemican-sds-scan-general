from datetime import datetime

from app.models.base_model import BaseModel
from sqlalchemy import (Boolean, Column, DateTime, ForeignKey, Integer,
                        Sequence, String)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp


class DynamicList(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list"

    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.now(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)
    id = Column(
        Integer,
        Sequence("dynamic_list_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    name = Column(String, index=True)
    description = Column(String, index=True)
    created_by = Column(String, ForeignKey("user.uuid"), index=True)
    created_user = relationship("User", uselist=False, back_populates="created_dynamic_lists", foreign_keys=created_by, lazy="noload")
    query = Column(String)
    is_query_ready = Column(Boolean, server_default="True", nullable=False)
    suspended_at = Column(DateTime, nullable=True)
    highlight = Column(JSONB, nullable=True)
    last_count = Column(Integer, default=0)
    company_id = Column(
        String, ForeignKey("company.uuid", ondelete="CASCADE"), nullable=False
    )
    company = relationship("Company")
    
