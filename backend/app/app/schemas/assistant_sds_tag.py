from pydantic import BaseModel
from datetime import datetime

class SdsTagBase(BaseModel):
  company_id: str
  sds_id: str
  tag_id: int
  actice: bool
