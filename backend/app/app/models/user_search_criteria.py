from sqlalchemy import Column, String, ForeignKey, Integer, JSON
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel

class UserSearchCriteria(BaseModel):
    __tablename__ = "user_search_criteria"

    uuid = Column(String, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("user.uuid"))
    company_id = Column(String, ForeignKey("company.uuid"))
    name = Column(String, nullable=False)
    criteria = Column(JSON, nullable=False, default={})

    user = relationship("User", back_populates="search_criteria", lazy="noload")
