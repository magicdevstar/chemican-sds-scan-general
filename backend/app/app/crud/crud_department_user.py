from typing import List

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import DepartmentUser
from app.schemas import DepartmentUserCreate


class CRUDDepartmentUser(CRUDBase[DepartmentUser, DepartmentUserCreate, None]):
    def create(self, db: Session, *, obj_in: DepartmentUserCreate) -> DepartmentUser:
        db_obj = DepartmentUser(
            department_id=obj_in.department_id,
            user_id=obj_in.user_id,
        )
        db.add(db_obj)
        db.flush()

        return db_obj

    def bulk_create(self, db: Session, *, list_obj_in: List[DepartmentUserCreate]) -> List[DepartmentUser]:
        department_users = [DepartmentUser(
            department_id=d.department_id,
            user_id=d.user_id,
        ) for d in list_obj_in]
        db.add_all(department_users)
        db.flush()
        return department_users

    def update(self, db: Session, *, user_id: str, list_obj_in: List[DepartmentUserCreate]) -> List[DepartmentUser]:
        self.delete_all_by_user_id(db, user_id=user_id)
        if len(list_obj_in) == 0:
            return []
        return self.bulk_create(db=db, list_obj_in=list_obj_in)

    def bulk_update(self, db: Session, *, list_obj_in: List[DepartmentUserCreate]):
        user_id_list = [d.user_id for d in list_obj_in]
        db.query(DepartmentUser).filter(DepartmentUser.user_id.in_(user_id_list)).delete(synchronize_session='fetch')
        department_users = [DepartmentUser(
            department_id=d.department_id,
            user_id=d.user_id,
        ) for d in list_obj_in]
        db.add_all(department_users)
        db.flush()


    def delete_all_by_user_id(
            self, db: Session, *, user_id: str
    ) -> None:
        db.query(DepartmentUser).filter(DepartmentUser.user_id == user_id).delete(synchronize_session='fetch')
        db.flush()


department_user = CRUDDepartmentUser(DepartmentUser)
