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
    def get_by_id(self, db: Session, *, id: int) -> Optional[DynamicListVersion]:
        return db.query(DynamicListVersion).filter(DynamicListVersion.id == id).first()

    def get_by_dynamic_list_id(self, db: Session, *, dynamic_list_id: int) -> List[DynamicListVersion]:
        return db.query(DynamicListVersion).filter(DynamicListVersion.dynamic_list_id == dynamic_list_id).order_by(desc(DynamicListVersion.updated_at)).all()

    def get_latest_update_by_dynamic_list_id(self, db: Session, *, dynamic_list_id: int) -> Optional[DynamicListVersion]:
        # 最新のupdated_atを持つdynamic_list_versionを取得
        return db.query(DynamicListVersion).filter(DynamicListVersion.dynamic_list_id == dynamic_list_id).order_by(desc(DynamicListVersion.updated_at)).first()

    def count(self, db: Session) -> int:
        return db.query(DynamicListVersion).count()

dynamic_list_version = CRUDDynamicListVersion(DynamicListVersion)
