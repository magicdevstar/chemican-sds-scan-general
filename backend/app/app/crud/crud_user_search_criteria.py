import uuid
from datetime import datetime

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import UserSearchCriteria
from app.schemas.user_search_criteria import UserSearchCriteriaCreate, UserSearchCriteriaUpdate


class CRUDUserSearchCriteria(CRUDBase[UserSearchCriteria, UserSearchCriteriaCreate, UserSearchCriteriaUpdate]):

    def get_all_by_user_id(self, db: Session, *, user_id: str) -> UserSearchCriteria:
        return (db.query(UserSearchCriteria)
                .filter(UserSearchCriteria.user_id == user_id)
                .filter(UserSearchCriteria.deleted_at.is_(None))
                .all())

    def get_by_name(self, db: Session, *, name: str, user_id: str) -> UserSearchCriteria:
        return (db.query(UserSearchCriteria)
                .filter(UserSearchCriteria.name == name)
                .filter(UserSearchCriteria.user_id == user_id)
                .filter(UserSearchCriteria.deleted_at.is_(None))
                .first())


    def create(self, db: Session, *, obj_in: UserSearchCriteriaCreate) -> UserSearchCriteria:
        db_obj = UserSearchCriteria(
            uuid=str(uuid.uuid4()),
            user_id=obj_in.user_id,
            company_id=obj_in.company_id,
            name=obj_in.name,
            criteria=obj_in.criteria
        )
        db.add(db_obj)
        db.flush()
        return db_obj


    def update_name(self, db: Session, *, id: str, name: str) -> UserSearchCriteria:
        db_obj = (db.query(UserSearchCriteria)
                  .filter(UserSearchCriteria.uuid == id)
                  .filter(UserSearchCriteria.deleted_at.is_(None))
                  .first())
        if db_obj:
            db_obj.name = name
            db.flush()
        return db_obj


    def delete(self, db: Session, *, id: str) -> None:
        db_obj = (db.query(UserSearchCriteria)
                  .filter(UserSearchCriteria.uuid == id)
                  .filter(UserSearchCriteria.deleted_at.is_(None))
                  .first())
        if db_obj:
            db_obj.deleted_at = datetime.now()
            db.flush()


user_search_criteria = CRUDUserSearchCriteria(UserSearchCriteria)
