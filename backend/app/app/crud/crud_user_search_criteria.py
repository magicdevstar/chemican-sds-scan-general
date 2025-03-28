from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import UserSearchCriteria
from app.schemas.user_search_criteria import UserSearchCriteriaCreate, UserSearchCriteriaUpdate


class CRUDUserSearchCriteria(CRUDBase[UserSearchCriteria, UserSearchCriteriaCreate, UserSearchCriteriaUpdate]):

    def create(self, db: Session, *, obj_in: UserSearchCriteriaCreate) -> UserSearchCriteria:
        db_obj = UserSearchCriteria(
            user_id=obj_in.user_id,
            company_id=obj_in.company_id,
            name=obj_in.name,
            conditions=obj_in.conditions
        )
        db.add(db_obj)
        db.flush()
        return db_obj


user_search_criteria = CRUDUserSearchCriteria(UserSearchCriteria)
