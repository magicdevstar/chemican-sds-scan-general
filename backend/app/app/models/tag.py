from sqlalchemy import Column, Integer, String
from app.models.base_model import BaseModel

class Tag(BaseModel):
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
