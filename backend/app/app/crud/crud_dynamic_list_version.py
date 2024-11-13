from datetime import datetime
from typing import List, Optional, TypedDict
from app.crud.base import CRUDBase
from app.models.dynamic_list_version import DynamicListVersion
from app.schemas.dynamic_list_version import DynamicListVersionCreate, DynamicListVersionUpdate
from sqlalchemy.orm import Session
from sqlalchemy import desc

# UpdateDynamicListDict の定義を追加
class UpdateDynamicListDict(TypedDict):
    id: int
    suspended_at: Optional[datetime]

class CRUDDynamicListVersion(CRUDBase[DynamicListVersion, DynamicListVersionCreate, DynamicListVersionUpdate]):
    def create(self, db: Session, *, obj_in: DynamicListVersionCreate) -> DynamicListVersion:
        db_obj = DynamicListVersion(
            dynamic_list_id=obj_in.dynamic_list_id,
            version_name=obj_in.version_name,
            updated_company_id=obj_in.updated_company_id,
            updated_user_id=obj_in.updated_user_id,
            update_content=obj_in.update_content,
            created_at=obj_in.created_at,
            updated_at=obj_in.updated_at,
        )
        db.add(db_obj)
        db.flush()  # Ensuring the db_obj is inserted and available for other queries
        return db_obj

    def get_by_id(self, db: Session, *, id: int) -> Optional[DynamicListVersion]:
        return db.query(DynamicListVersion).filter(DynamicListVersion.id == id).first()

    def get_by_dynamic_list_id(self, db: Session, *, dynamic_list_id: int) -> List[DynamicListVersion]:
        return db.query(DynamicListVersion).filter(DynamicListVersion.dynamic_list_id == dynamic_list_id).order_by(desc(DynamicListVersion.updated_at)).all()

    def get_latest_update_by_dynamic_list_id(self, db: Session, *, dynamic_list_id: int) -> Optional[DynamicListVersion]:
        # 最新のupdated_atを持つdynamic_list_versionを取得
        return db.query(DynamicListVersion).filter(DynamicListVersion.dynamic_list_id == dynamic_list_id).order_by(desc(DynamicListVersion.updated_at)).first()

    def count(self, db: Session) -> int:
        return db.query(DynamicListVersion).count()

    def bulk_update(self, db: Session, *, list: List[UpdateDynamicListDict]):
        db.bulk_update_mappings(DynamicListVersion, list)
        db.flush()

dynamic_list_version = CRUDDynamicListVersion(DynamicListVersion)
