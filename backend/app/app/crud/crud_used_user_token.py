from typing import Optional

from sqlalchemy.orm import Session

from app.constant.enum import UsedTokenType
from app.crud.base import CRUDBase
from app.models import UsedUserToken
from app.schemas.used_user_token import UsedUserTokenCreate


class CRUDUsedUserToken(CRUDBase[UsedUserToken, UsedUserTokenCreate, None]):
    def get_by_id_and_user_id_and_type(self, db: Session, *, id: str, user_id: str, type: int) -> Optional[UsedUserToken]:
        return (db
                .query(UsedUserToken)
                .filter(UsedUserToken.id == id)
                .filter(UsedUserToken.user_id == user_id)
                .filter(UsedUserToken.type == type)
                .first())

    # フロントエンドでの token の検証に使用。 access_token, tfa_token に関しては検証しない
    def get_for_verify(self, db: Session, *, id: str, user_id: str) -> Optional[UsedUserToken]:
        return (db
                .query(UsedUserToken)
                .filter(UsedUserToken.id == id)
                .filter(UsedUserToken.user_id == user_id)
                .filter(UsedUserToken.type.in_([UsedTokenType.PASSWORD_RESET.value, UsedTokenType.ACTIVATION.value]))
                .first())


    def create(self, db: Session, *, obj_in: UsedUserTokenCreate) -> UsedUserToken:
        db_obj = UsedUserToken(
            id=obj_in.id,
            user_id=obj_in.user_id,
            company_id=obj_in.company_id,
            type=obj_in.type,
            expired_at=obj_in.expired_at,
        )
        db.add(db_obj)
        db.flush()

        return db_obj

    def delete_by_id(self, db: Session, *, id: str):
        (db.query(UsedUserToken)
         .filter(UsedUserToken.id == id)
         .delete(synchronize_session='fetch'))
        db.flush()


    def delete_by_user_id(self, db: Session, *, user_id: str):
        (db.query(UsedUserToken)
         .filter(UsedUserToken.user_id == user_id)
         .delete(synchronize_session='fetch'))
        db.flush()


    def delete_password_reset_token_by_user_id(self, db: Session, *, user_id: str):
        (db.query(UsedUserToken)
         .filter(UsedUserToken.user_id == user_id)
         .filter(UsedUserToken.type == UsedTokenType.PASSWORD_RESET.value)
         .delete())
        db.flush()


    def delete_activation_token_by_user_id(self, db: Session, *, user_id: str):
        (db.query(UsedUserToken)
         .filter(UsedUserToken.user_id == user_id)
         .filter(UsedUserToken.type == UsedTokenType.ACTIVATION.value)
         .delete())
        db.flush()


    def delete_tfa_token_by_user_id(self, db: Session, *, user_id: str):
        (db.query(UsedUserToken)
         .filter(UsedUserToken.user_id == user_id)
         .filter(UsedUserToken.type == UsedTokenType.TFA_TOKEN.value)
         .delete())
        db.flush()


used_user_token = CRUDUsedUserToken(UsedUserToken)
