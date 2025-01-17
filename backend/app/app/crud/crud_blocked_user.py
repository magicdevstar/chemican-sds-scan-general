from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models import BlockedUser

class CRUDBlockedUser(CRUDBase[BlockedUser, None, None]):
    def get_by_user_id(self, db: Session, *, user_id: str):
        return db.query(BlockedUser).filter(BlockedUser.user_id == user_id).first()

    def delete_by_user_id(self, db: Session, *, user_id: str):
        blocked_user = self.get_by_user_id(db, user_id=user_id)
        if blocked_user is None:
            return
        db.delete(blocked_user)
        db.flush()


blocked_user = CRUDBlockedUser(BlockedUser)
