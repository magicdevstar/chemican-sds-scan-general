from pydantic import BaseModel
from datetime import datetime

class SdsTagBase(BaseModel):
  company_id: str
  sds_id: str
  tag_id: int
  active: bool

class SdsTagCreate(SdsTagBase):
  pass

class SdsTagUpdate(BaseModel):
  active: bool
  pass
