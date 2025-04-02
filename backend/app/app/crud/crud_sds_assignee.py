from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import SdsAssignee
from app.schemas import SdsAssigneeCreate


class CRUDSdsAssignee(CRUDBase[SdsAssignee, SdsAssigneeCreate, None]):
    def create_bulk(self, db: Session, *, list_obj_in: list[SdsAssigneeCreate]) -> list[SdsAssignee]:
        sds_assignees = [SdsAssignee(
            sds_id=d.sds_id,
            user_id=d.user_id,
        ) for d in list_obj_in]
        db.add_all(sds_assignees)
        db.flush()
        return sds_assignees

    def update(self, db: Session, *, sds_id: str, list_obj_in: list[SdsAssigneeCreate]) -> list[SdsAssignee]:
        self.delete_by_sds_id(db, sds_id=sds_id)
        if len(list_obj_in) == 0:
            return []
        return self.create_bulk(db=db, list_obj_in=list_obj_in)

    def delete_by_sds_id(self, db: Session, *, sds_id: str) -> None:
        (db.query(SdsAssignee)
         .filter(SdsAssignee.sds_id == sds_id)
         .delete())
        db.flush()

sds_assignee = CRUDSdsAssignee(SdsAssignee)
