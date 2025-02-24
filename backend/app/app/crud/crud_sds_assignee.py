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

sds_assignee = CRUDSdsAssignee(SdsAssignee)
