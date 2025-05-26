from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models import SdsEditHistory

class CRUDSdsEditHistory(CRUDBase[SdsEditHistory, None, None]):
    def get(self, db: Session, uuid: str):
        return db.query(SdsEditHistory).filter(SdsEditHistory.uuid == uuid).first()

    def get_by_sds_id(self, db: Session, sds_id: str):
        return db.query(SdsEditHistory).filter(SdsEditHistory.sds_id == sds_id).all()


sds_edit_history = CRUDSdsEditHistory(SdsEditHistory)
