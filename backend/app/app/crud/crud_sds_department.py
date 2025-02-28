from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import SdsDepartment
from app.schemas.sds_department import SdsDepartmentCreate


class CRUDSdsDepartment(CRUDBase[SdsDepartment, SdsDepartmentCreate, None]):
    def create_bulk(self, db: Session, *, list_obj_in: list[SdsDepartmentCreate]) -> list[SdsDepartment]:
        list_db_obj = [
            SdsDepartment(
                department_id=obj_in.department_id,
                sds_id=obj_in.sds_id,
            )
            for obj_in in list_obj_in
        ]
        db.add_all(list_db_obj)
        db.flush()
        return list_db_obj

    def update(self, db: Session, *, sds_id: str, list_obj_in: list[SdsDepartmentCreate]) -> list[SdsDepartment]:
        self.delete_by_sds_id(db, sds_id=sds_id)
        if len(list_obj_in) == 0:
            return []
        return self.create_bulk(db=db, list_obj_in=list_obj_in)

    def delete_by_sds_id(self, db: Session, *, sds_id: str) -> None:
        (db.query(SdsDepartment)
         .filter(SdsDepartment.sds_id == sds_id)
         .delete(synchronize_session='fetch'))
        db.flush()

    def delete_by_sds_id_list_and_department_id_list(self, db: Session, *, sds_id_list: list[str], department_id_list: list[str]) -> None:
        (db.query(SdsDepartment)
         .filter(SdsDepartment.sds_id.in_(sds_id_list))
         .filter(SdsDepartment.department_id.in_(department_id_list))
         .delete(synchronize_session='fetch'))
        db.flush()


sds_department = CRUDSdsDepartment(SdsDepartment)
