from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr
from app.models.base_model import BaseModel


class SdsExportQuery(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_export_query"

    id = Column(
        Integer,
        Sequence("sds_export_query_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    company_id = Column(String, ForeignKey("company.uuid"))
    file_format = Column(String, nullable=False)
    export_format = Column(String)
    sort = Column(String, nullable=False)
    query = Column(String)
    is_dynamic_sql = Column(Boolean, default=False, nullable=False)
    deleted_at = Column(DateTime)

    company = relationship("Company", back_populates="sds_export_queries", uselist=False)
