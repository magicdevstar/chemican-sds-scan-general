from sqlalchemy import Column, Integer, String, Sequence, ForeignKey, ARRAY
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel

class BulkDownloadLog(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "bulk_download_log"

    id = Column(
        Integer, 
        Sequence("bulk_download_log_id_seq", start=1),
        primary_key=True, 
        autoincrement=True, 
        index=True
    )
    company_id = Column(String, ForeignKey("company.uuid"))
    sds_list = Column(ARRAY(String), nullable=False)
    