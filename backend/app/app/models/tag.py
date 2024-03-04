from sqlalchemy import Column, Integer, String
from app.models.base_model import BaseModel
from .tag_sds_association import tag_sds_association

class Tag(BaseModel):
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    sdss = relationship("Sds", secondary=tag_sds_association, back_populates="tags")
