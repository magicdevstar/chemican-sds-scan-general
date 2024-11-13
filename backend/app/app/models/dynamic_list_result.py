from app.constant.enum import SourceTypeId
from app.models.base_model import BaseModel
from app.models.sds import Sds
from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String, case
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.ext.hybrid import hybrid_property
from datetime import datetime, timedelta
from sqlalchemy.sql.expression import ColumnElement


def get_new_treshold_date() -> datetime:
    return datetime.now() - timedelta(days=14)


class DynamicListResult(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list_result"

    deleted_at = Column(DateTime, default=None, nullable=True)
    id = Column(
        Integer,
        Sequence("dynamic_list_result_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    company_id = Column(
        String, ForeignKey("company.uuid", ondelete="CASCADE"), nullable=False
    )
    user_id = Column(
        String, ForeignKey("user.uuid", ondelete="CASCADE"), nullable=True
    )
    sds_id = Column(String, ForeignKey("sds.uuid", ondelete="CASCADE"), nullable=False)
    dynamic_list_id = Column(
        Integer, ForeignKey("dynamic_list.id", ondelete="CASCADE"), nullable=False
    )
    source = Column(Integer, nullable=False, server_default=str(SourceTypeId.BATCH.value))
    cause = Column(String, nullable=False, server_default="")
    note = Column(String, nullable=False, server_default="")

    sds = relationship("Sds", back_populates="dynamic_list_result")
    dynamic_list_version_id = Column(
        Integer, ForeignKey("dynamic_list_version.id", ondelete="CASCADE"), nullable=False
    )
    dynamic_list_version = relationship("DynamicListVersion", back_populates="dynamic_list_results")

    @hybrid_property
    def is_new_checklist(self) -> bool:
        return self.created_at >= get_new_treshold_date()

    @is_new_checklist.expression
    def is_new_checklist(cls) -> ColumnElement:
        return case(
            [(cls.created_at >= get_new_treshold_date(), True)],
            else_=False
        )

    @hybrid_property
    def is_new_sds(self) -> bool:
        if self.sds:
            return self.sds.created_at >= get_new_treshold_date()
        else:
            False

    @is_new_sds.expression
    def is_new_sds(cls) -> ColumnElement:
        return case(
            [(cls.sds.has(Sds.created_at >= get_new_treshold_date()), True)],
            else_=False
        )
