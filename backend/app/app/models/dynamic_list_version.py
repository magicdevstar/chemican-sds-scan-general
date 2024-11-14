from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Sequence
from sqlalchemy.orm import relationship
from app.models.base_model import BaseModel
from datetime import datetime, timezone

class DynamicListVersion(BaseModel):
    __tablename__ = "dynamic_list_version"

    id = Column(Integer, Sequence("dynamic_list_version_id_seq", start=1), primary_key=True, nullable=False)
    dynamic_list_id = Column(Integer, ForeignKey("dynamic_list.id", ondelete="CASCADE"), nullable=False)
    version_name = Column(String, nullable=False)
    updated_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))
    updated_company_id = Column(String, nullable=False)
    updated_user_id = Column(String, nullable=False)
    update_content = Column(String, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))
    deleted_at = Column(DateTime, nullable=True)

    dynamic_list = relationship("DynamicList", back_populates="versions")
    dynamic_list_results = relationship("DynamicListResult", back_populates="dynamic_list_version")
    updated_company = relationship("Company", back_populates="dynamic_list_versions")
    updated_user = relationship("User", back_populates="dynamic_list_versions")