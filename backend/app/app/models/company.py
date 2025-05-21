from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr

from app.constant.enum import PlanId, AttachmentLimitId
from app.models.base_model import BaseModel


class Company(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "company"

    deleted_at = Column(DateTime, default=None, nullable=True)
    uuid = Column(String, primary_key=True, index=True)
    name = Column(String, index=True)
    phone = Column(String, default=None)
    customer_id = Column(String, index=True)
    next_paid_at = Column(DateTime)
    renewed_at = Column(DateTime, default=None)
    subscribed_at = Column(DateTime, default=None)
    sds_expiration_years = Column(Integer, default=5, nullable=False)
    plan_id = Column(
        "plan_id", Integer, ForeignKey("m_plan.id"), default=f"{PlanId.FREE}"
    )
    attachment_limit_id = Column(
        "attachment_limit_id", Integer, ForeignKey("m_attachment_limit.id"), default=f"{AttachmentLimitId.LIMIT_1}"
    )
    subscription_id = Column("subscription_id", String, default="")
    users = relationship("User", back_populates="company")
    admin_users = relationship("AdminUser", back_populates="company")
    sdses = relationship("Sds", back_populates="company")
    whitelist_ips = relationship("WhitelistIp", back_populates="company")
    active_features = relationship(
        "MCompanyFeature",
        secondary="company_active_feature",
        back_populates="companies",
        uselist=True,
        lazy="noload"
    )
    custom_export_formats = relationship("CompanyCustomExportFormat", back_populates="company")
    periodic_export_logs = relationship("CompanyPeriodicExportLog", back_populates="company", lazy="noload")
    periodic_export_settings = relationship("CompanyPeriodicExportSetting", back_populates="company", lazy="noload")
    used_user_tokens = relationship("UsedUserToken", back_populates="company", uselist=True, lazy="noload")
