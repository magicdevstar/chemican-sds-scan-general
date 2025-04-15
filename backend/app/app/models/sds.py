import importlib

from app.constant.enum import StatusId, RevisionStatus
from app.models.base_model import BaseModel
from sqlalchemy.orm.query import Query
from sqlalchemy import (Column, Date, DateTime, ForeignKey, Integer, Sequence,
                        String, Text, desc)
from sqlalchemy.ext.declarative import declared_attr
from datetime import datetime, date
from sqlalchemy.orm import relationship, object_session, remote, foreign, load_only
from sqlalchemy.sql import func, text, and_
from typing import TypedDict, List, Optional
from dateutil.relativedelta import relativedelta


class SdsRevision(TypedDict):
    uuid: str
    revised_at: Optional[date]
    name: str

class Sds(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds"
    id = Column(Integer, Sequence("sds_id_seq", start=1), autoincrement=True)
    uuid = Column(String(), primary_key=True, index=True, nullable=False)
    company_id = Column(String, ForeignKey("company.uuid"))
    name = Column(String, index=True)
    replaced_name = Column(String, index=True)
    timestamp = Column(Integer, nullable=False)
    created_by = Column(String, ForeignKey("user.uuid"), nullable=True)
    updated_by = Column(String, ForeignKey("user.uuid"), nullable=True)
    status_id = Column(
        "status_id", Integer, ForeignKey("m_status.id"), default=f"{StatusId.DEFAULT}"
    )
    note = Column(Text, nullable=False, default="")
    admin_note = Column(Text, nullable=False, default="")
    # revision_group_uuid implementation
    # revision_group_uuid = Column(String, nullable=True, default=None)

    published_at = Column(Date, default=None, nullable=True)
    revised_at = Column(Date, default=None, nullable=True)
    supplier_confirmed_at = Column(Date, default=None, nullable=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
    assessed_at = Column(Date, default=None, nullable=True)
    hash_value = Column(String(64), index=True, nullable=True)  # SHA-256 hash

    company = relationship("Company", back_populates="sdses")
    user_reanalysis_comment = relationship(
        "UserReanalysisComment", back_populates="sds", uselist=True, lazy="noload",
        foreign_keys="[UserReanalysisComment.sds_id]",
        primaryjoin="and_(Sds.uuid==UserReanalysisComment.sds_id)",
    )
    assignee_users = relationship(
        "User",
        secondary="sds_assignee",
        back_populates="assigned_sdses",
        uselist=True,
        lazy="noload"
    )
    created_user = relationship("User", back_populates="created_sdses",
                                uselist=False, foreign_keys=[created_by], lazy="noload")
    departments = relationship(
        "Department",
        secondary="sds_department",
        back_populates="sdses",
        uselist=True,
        order_by="Department.created_at.asc()",
        lazy="noload"
    )
    updated_user = relationship(
        "User",
        back_populates="updated_sdses",
        uselist=False,
        foreign_keys=[updated_by], lazy="noload"
    )
    assistant_logs = relationship(
        "AssistantLog",
        back_populates="sds",
        uselist=True,
        lazy="noload",
        primaryjoin="and_(Sds.uuid==AssistantLog.sds_id, AssistantLog.deleted_at.is_(None))",
    )
    assistant_log_cross_checks = relationship(
        "AssistantLogCrossCheck",
        back_populates="sds",
        uselist=True,
        lazy="noload",
        primaryjoin="and_(Sds.uuid==AssistantLogCrossCheck.sds_id, AssistantLogCrossCheck.deleted_at.is_(None))",
    )
    assistant_log_cannot_analysis = relationship(
        "AssistantLogCannotAnalysis",
        back_populates="sds",
        uselist=True,
        lazy="noload",
    )
    assistant_log_reconfirmation = relationship(
        "AssistantLogReconfirmation", back_populates="sds", uselist=True, lazy="noload",
    )
    sds_products = relationship(
        "SdsProduct",
        back_populates="sds",
        uselist=True,
        lazy="noload",
        primaryjoin="and_(Sds.uuid==SdsProduct.sds_id, SdsProduct.deleted_at.is_(None))",
        order_by='SdsProduct.id.asc()'
    )
    sds_section8_list = relationship(
        "SdsSection8",
        back_populates="sds",
        uselist=True,
        lazy="noload",
        primaryjoin="and_(Sds.uuid==SdsSection8.sds_id, SdsSection8.deleted_at.is_(None))",
    )
    sds_section14 = relationship(
        "SdsSection14", back_populates="sds", uselist=False, lazy="noload",
    )
    sds_type = relationship(
        "SdsType", back_populates="sds", uselist=False, lazy="noload",
    )
    sds_section_updated_by_ai = relationship(
        "SdsSectionUpdatedByAi", back_populates="sds", uselist=False, lazy="noload",
    )
    dynamic_list_result = relationship(
        "DynamicListResult", back_populates="sds", uselist=True, lazy="noload", primaryjoin="and_(Sds.uuid==DynamicListResult.sds_id, DynamicListResult.deleted_at.is_(None))",
    )
    tags = relationship('Tag', secondary='sds_tag', back_populates='sds')
    attachments = relationship(
        "SdsAttachment",
        primaryjoin="and_(Sds.uuid==SdsAttachment.sds_id, SdsAttachment.deleted_at.is_(None))",
        lazy='joined'
    )
    product_codes = relationship(
        "SdsProductCode",
        primaryjoin="and_(Sds.uuid==SdsProductCode.sds_id)",
        lazy='joined'
    )

    def get_revisions(
        self,
        include_self: Optional[bool] = False
    ) -> List[SdsRevision]:
        models = importlib.import_module("app.models")
        SdsProduct = models.SdsProduct
        SdsSection1Manufacturer = models.SdsSection1Manufacturer
        db = object_session(self)
        if db is None:
            raise ValueError("No session bound to the object.")
        current_sds_info = db.query(
            SdsSection1Manufacturer.name, SdsProduct.name
        ).join(SdsProduct).filter(SdsProduct.sds_id == self.uuid).first()

        if current_sds_info:
            current_sds_manufacturer_name, current_sds_product_name = current_sds_info

            # 同じ製造元名と製品名を持ち現在のsdsを省いてcompanyIDが一致しているSDSのリストを取得してフィルタリング
            filtered_sds_list = (
                db.query(Sds)
                .join(SdsProduct)
                .join(SdsSection1Manufacturer)
                .filter(
                    Sds.company_id == self.company_id,
                    True if include_self else Sds.uuid != self.uuid,
                    Sds.deleted_at.is_(None),
                    SdsSection1Manufacturer.name == current_sds_manufacturer_name,
                    SdsProduct.name == current_sds_product_name,
                )
                .all()
            )

            filtered_sds_list_sorted = sorted(
                filtered_sds_list,
                key=(
                    lambda s: s.revised_at if s.revised_at else date.min
                ),
                reverse=True
            )

            return [
                {"uuid": s.uuid, "revised_at": s.revised_at, "name": s.name}
                for s in filtered_sds_list_sorted
            ]
        return []

    def get_revision_status(self) -> Optional[RevisionStatus]:
        if not self.revised_at:
            return None

        revisions = self.get_revisions(include_self=True)
        has_revision = len(revisions) > 0
        # treat sds that doesn't have revision to be latest
        is_latest = not has_revision or self.uuid == revisions[0].get("uuid")
        if not is_latest:
            return RevisionStatus.OLD

        five_years_ago = (datetime.now() - relativedelta(years=5)).date()
        if self.revised_at <= five_years_ago:  # revision expired
            # TODO: also check output when supplier_confirmed_at is None
            if (
                not self.supplier_confirmed_at
                or
                self.supplier_confirmed_at < five_years_ago  # confirmation expired
            ):
                return RevisionStatus.NEED_REVISION
            return RevisionStatus.SUPPLIER_CONFIRMED
        return RevisionStatus.REVISED

    # use these get_revisions and get_revision_status functions for revision_group_uuid implemntation
    '''
    def get_revisions(
        self,
        include_self: Optional[bool] = False
    ) -> List[SdsRevision]:
        db = object_session(self)
        revisions = db.query(Sds).filter(
            and_(
                Sds.uuid != self.uuid if not include_self else True,
                Sds.deleted_at.is_(None),
                Sds.revision_group_uuid.isnot(None),
                Sds.revision_group_uuid == self.revision_group_uuid
            )
        ).order_by(
            desc(Sds.revised_at)
        ).all()

        if len(revisions):
            filtered_sds_list_sorted = sorted(
                revisions,
                key=(
                    lambda s: s.revised_at if s.revised_at else date.min
                ),
                reverse=True
            )

            return [
                {
                    "uuid": s.uuid,
                    "revised_at": s.revised_at,
                    "name": s.name,
                }
                for s in filtered_sds_list_sorted
            ]
        return []

    def get_revision_status(self) -> Optional[RevisionStatus]:
        if not self.revised_at:
            return None
        revisions = self.get_revisions(include_self=True)
        has_revision = self.revision_group_uuid is not None or len(revisions) > 1 # check more than one because self_include is true

        # treat sds that doesn't have revision to be latest
        is_latest = not has_revision or self.uuid == revisions[0]["uuid"]
        if not is_latest:
            return RevisionStatus.OLD

        five_years_ago = (datetime.now() - relativedelta(years=5)).date()
        if self.revised_at <= five_years_ago:  # revision expired
            # TODO: also check output when supplier_confirmed_at is None
            if (
                not self.supplier_confirmed_at
                or
                self.supplier_confirmed_at < five_years_ago  # confirmation expired
            ):
                return RevisionStatus.NEED_REVISION
            return RevisionStatus.SUPPLIER_CONFIRMED
        return RevisionStatus.REVISED
    '''
