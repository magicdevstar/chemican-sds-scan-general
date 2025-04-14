from datetime import datetime
from sqlalchemy import and_
from sqlalchemy.orm import Session
from typing import List, Optional
from app.crud.base import CRUDBase
from app.models.company_periodic_export_setting import CompanyPeriodicExportSetting
from app.schemas.company_periodic_export_setting import (
    CompanyPeriodicExportSettingBase,
    CompanyPeriodicExportSettingCreate,
)
from app.models.company import Company
from app.models.user import User


class CRUDCompanyPeriodicExportSetting(
    CRUDBase[
        CompanyPeriodicExportSetting,
        CompanyPeriodicExportSettingBase,
        CompanyPeriodicExportSettingCreate,
    ]
):
    def get_by_id(
        self, db: Session, *, id: int
    ) -> Optional[CompanyPeriodicExportSetting]:
        return (
            db.query(CompanyPeriodicExportSetting)
            .outerjoin(
                Company,
                and_(
                    Company.uuid == CompanyPeriodicExportSetting.company_id,
                    Company.deleted_at.is_(None),
                ),
            )
            .outerjoin(
                User,
                and_(
                    User.uuid == CompanyPeriodicExportSetting.user_id,
                    User.deleted_at.is_(None),
                ),
            )
            .filter(
                CompanyPeriodicExportSetting.id == id,
                CompanyPeriodicExportSetting.deleted_at.is_(None),
            )
            .first()
        )

    def get_by_company_id(
        self, db: Session, *, company_id: str
    ) -> List[CompanyPeriodicExportSetting]:
        return (
            db.query(CompanyPeriodicExportSetting)
            .outerjoin(
                User,
                User.uuid == CompanyPeriodicExportSetting.user_id,
            )
            .filter(
                CompanyPeriodicExportSetting.company_id == company_id,
                CompanyPeriodicExportSetting.deleted_at.is_(None),
            )
            .order_by(CompanyPeriodicExportSetting.created_at.asc())
            .all()
        )

    def get_detail(
        self, db: Session, *, id: int, company_id: str
    ) -> Optional[CompanyPeriodicExportSetting]:
        return (
            db.query(CompanyPeriodicExportSetting)
            .filter(
                CompanyPeriodicExportSetting.id == id,
                CompanyPeriodicExportSetting.company_id == company_id,
                CompanyPeriodicExportSetting.deleted_at.is_(None),
            )
            .order_by(CompanyPeriodicExportSetting.created_at.asc())
            .first()
        )

    def find_enabled_schedules(
        self, db: Session, *, next_execute_at: datetime
    ) -> List[CompanyPeriodicExportSetting]:
        return (
            db.query(CompanyPeriodicExportSetting)
            .outerjoin(
                Company,
                and_(
                    Company.uuid == CompanyPeriodicExportSetting.company_id,
                    Company.deleted_at.is_(None),
                ),
            )
            .outerjoin(
                User,
                and_(
                    User.uuid == CompanyPeriodicExportSetting.user_id,
                    User.deleted_at.is_(None),
                ),
            )
            .filter(
                CompanyPeriodicExportSetting.next_execute_at.isnot(None),
                CompanyPeriodicExportSetting.deleted_at.is_(None),
            )
            .order_by(CompanyPeriodicExportSetting.created_at.asc())
            .all()
        )

    def find_ready_schedules(
        self, db: Session, *, next_execute_at: datetime
    ) -> List[CompanyPeriodicExportSetting]:
        return (
            db.query(CompanyPeriodicExportSetting)
            .outerjoin(
                Company,
                and_(
                    Company.uuid == CompanyPeriodicExportSetting.company_id,
                    Company.deleted_at.is_(None),
                ),
            )
            .outerjoin(
                User,
                and_(
                    User.uuid == CompanyPeriodicExportSetting.user_id,
                    User.deleted_at.is_(None),
                ),
            )
            .filter(
                CompanyPeriodicExportSetting.next_execute_at.isnot(None),
                CompanyPeriodicExportSetting.next_execute_at <= next_execute_at,
                CompanyPeriodicExportSetting.deleted_at.is_(None),
            )
            .order_by(CompanyPeriodicExportSetting.created_at.asc())
            .all()
        )

    def delete_by_company_id(
        self, db: Session, *, id: int, company_id: str
    ) -> CompanyPeriodicExportSetting:
        setting = (
            db.query(CompanyPeriodicExportSetting)
            .join(
                Company,
                and_(
                    Company.uuid == company_id,
                    Company.deleted_at.is_(None),
                ),
            )
            .filter(
                CompanyPeriodicExportSetting.id == id,
                CompanyPeriodicExportSetting.deleted_at.is_(None),
            )
            .first()
        )
        if setting is None:
            raise Exception
        setting.deleted_at = datetime.now()

        db.flush()

        return setting

    def delete_all_by_company_id(self, db: Session, *, company_id: str):
        """企業に紐づく定期エクスポート設定を削除する"""
        db.execute(
            CompanyPeriodicExportSetting.__table__.delete()
            .where(
                CompanyPeriodicExportSetting.company_id == company_id,
                CompanyPeriodicExportSetting.deleted_at.is_(None),
            )
            .values(deleted_at=datetime.now())
        )
        db.flush()

    def disable(self, db: Session, *, id: int, company_id: str):
        """定期エクスポート設定を無効にする

        次回エクスポート日時がない場合を無効とする
        """
        setting = (
            db.query(CompanyPeriodicExportSetting)
            .join(
                Company,
                and_(
                    Company.uuid == company_id,
                    Company.deleted_at.is_(None),
                ),
            )
            .filter(
                CompanyPeriodicExportSetting.id == id,
                CompanyPeriodicExportSetting.deleted_at.is_(None),
            )
            .first()
        )
        if setting is None:
            raise Exception
        setting.next_execute_at = None

        db.flush()

        return setting

    def disable_all_by_user_id(self, db: Session, *, company_id: str, user_id: str):
        """ユーザーに紐づく定期エクスポート設定をすべて無効にする"""
        db.execute(
            CompanyPeriodicExportSetting.__table__.update()
            .where(
                CompanyPeriodicExportSetting.company_id == company_id,
                CompanyPeriodicExportSetting.user_id == user_id,
                CompanyPeriodicExportSetting.deleted_at.is_(None),
            )
            .values(next_execute_at=None)
        )
        db.flush()


company_periodic_export_setting = CRUDCompanyPeriodicExportSetting(
    CompanyPeriodicExportSetting
)
