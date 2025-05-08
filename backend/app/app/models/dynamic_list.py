from datetime import datetime, timedelta

from app.models.base_model import BaseModel
from app.models.dynamic_list_result import DynamicListResult
from sqlalchemy import ARRAY, Boolean, Column, DateTime, ForeignKey, Integer, Sequence, String, case, func, select, and_
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp
from sqlalchemy.sql.expression import ColumnElement
from sqlalchemy.ext.hybrid import hybrid_property


def get_new_threshold_date() -> datetime:
    return datetime.now() - timedelta(days=14)


class DynamicList(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list"

    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.now(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)
    id = Column(
        Integer,
        Sequence("dynamic_list_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    name = Column(String, index=True)
    description = Column(String, index=True)
    created_by = Column(String, ForeignKey("user.uuid"), index=True)
    created_user = relationship("User", uselist=False, back_populates="created_dynamic_lists", foreign_keys=created_by, lazy="noload")
    query = Column(String)
    is_query_ready = Column(Boolean, server_default="True", nullable=False)
    suspended_at = Column(DateTime, nullable=True)
    highlight = Column(JSONB, nullable=True)
    last_count = Column(Integer, default=0)
    law_ids = Column(ARRAY(Integer), nullable=True)
    regulation_ids = Column(ARRAY(Integer), nullable=True)
    dbt_types = Column(ARRAY(String), nullable=True)
    link = Column(String, nullable=True)
    company_id = Column(
        String, ForeignKey("company.uuid", ondelete="CASCADE"), nullable=False
    )
    company = relationship("Company")
    dynamic_list_results = relationship(
        "DynamicListResult",
        uselist=True,
        primaryjoin=(
            "and_("
            "DynamicList.id==DynamicListResult.dynamic_list_id, "
            "DynamicListResult.company_id==DynamicList.company_id, "
            "DynamicListResult.deleted_at.is_(None)"
            ")"
        )
    )
    versions = relationship("DynamicListVersion", back_populates="dynamic_list")


    @hybrid_property
    def is_new(self) -> bool:
        return self.created_at >= get_new_threshold_date()

    @is_new.expression
    def is_new(cls) -> ColumnElement:
        return case(
            [(cls.created_at >= get_new_threshold_date(), True)],
            else_=False
        )

    # has new sds counts
    @hybrid_property
    def new_sds_count(self) -> int:
        filtered = [result for result in self.dynamic_list_results if result.created_at >= get_new_threshold_date()]
        return len(filtered)

    @new_sds_count.expression
    def new_sds_count(cls) -> ColumnElement:
        return (
            select([func.count(DynamicListResult.id)])
            .where(and_(
                DynamicListResult.dynamic_list_id == cls.id,
                DynamicListResult.company_id == cls.company_id,
                DynamicListResult.deleted_at.is_(None),
            ))
            .filter(
                cls.dynamic_list_results.any(
                    DynamicListResult.created_at >= get_new_threshold_date()
                )
            )
            .label("new_sds_count")
        )

    # Total count of dynamic list results
    @hybrid_property
    def total(self) -> int:
        return len(self.dynamic_list_results)

    @total.expression
    def total(cls) -> ColumnElement:
        return (
            select([func.count(DynamicListResult.id)])
            .where(and_(
                DynamicListResult.dynamic_list_id == cls.id,
                DynamicListResult.company_id == cls.company_id,
                DynamicListResult.deleted_at.is_(None),
            ))
            .label("total")
        )
