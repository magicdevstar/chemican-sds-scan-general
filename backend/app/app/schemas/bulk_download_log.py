from app.schemas.base import BaseSchema
from typing import List
from datetime import datetime


class BulkDownloadLogBase(BaseSchema):
    pass


class BulkDownloadLogCreate(BulkDownloadLogBase):
    company_id: str
    pass
    
    
class BulkDownloadLogUpdate(BulkDownloadLogBase):
    pass