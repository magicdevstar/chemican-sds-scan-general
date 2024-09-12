import datetime
from typing import Any, Dict, List, Optional, Union

from app.core.security import get_password_hash, verify_password
from app.crud.base import CRUDBase
from app.models import Department, DepartmentUser
from app.models.admin_user import AdminUser
from app.schemas.admin_user import AdminUserCreate, AdminUserUpdate, AdminUserUpdatePassword
from fastapi.encoders import jsonable_encoder
from sqlalchemy import and_
from sqlalchemy.orm import Session, joinedload, noload


class CRUDAdminUser(CRUDBase[AdminUser, AdminUserCreate, AdminUserUpdate]):
    def get_all(self, db: Session, *, skip: int = 0, limit: int = 15,) -> List[AdminUser]:
        return (
            db.query(AdminUser)
            .filter(AdminUser.deleted_at.is_(None))
            .options(joinedload(AdminUser.company))
            .order_by(AdminUser.created_at.asc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_inactive_users_of_exact_age(self, db: Session, days: int) -> List[AdminUser]:
        target_date = datetime.datetime.now() - datetime.timedelta(days=days)
        return (
            db.query(AdminUser)
            .filter(AdminUser.is_active == False)
            .filter(AdminUser.deleted_at.is_(None))
            .filter(AdminUser.created_at >= target_date, AdminUser.created_at < target_date + datetime.timedelta(days=1))
            .all()
        )

    def get_inactive_users_older_than(self, db: Session, days: int) -> List[AdminUser]:
        target_date = datetime.datetime.now() - datetime.timedelta(days=days)
        return (
            db.query(AdminUser)
            .filter(AdminUser.is_active == False)
            .filter(AdminUser.deleted_at.is_(None))
            .filter(AdminUser.created_at < target_date)
            .all()
        )

    def count(self, db: Session) -> int:
        return db.query(AdminUser).filter(AdminUser.deleted_at.is_(None)).count()

    def get_by_email(self, db: Session, *, email: str) -> Optional[AdminUser]:
        return (
            db.query(AdminUser)
            .filter(AdminUser.email == email)
            .filter(AdminUser.deleted_at.is_(None))
            .first()
        )

    def get_by_uuid(self, db: Session, *, uuid: str) -> Optional[AdminUser]:
        return (
            db.query(AdminUser)
            .options(joinedload(AdminUser.role).joinedload("permissions"))
            .filter(AdminUser.uuid == uuid)
            .filter(AdminUser.deleted_at.is_(None))
            .first()
        )

    def get_active_user_by_department_id(self, db: Session, *, company_id: str, department_id: str) -> List[AdminUser]:
        return (
            db.query(AdminUser)
            # デフォルトの joinedload を無効化
            .options(noload(AdminUser.departments))
            .join(DepartmentUser, and_(DepartmentUser.department_id == department_id, AdminUser.uuid == DepartmentUser.user_id))
            .join(Department, Department.uuid == DepartmentUser.department_id)
            .filter(AdminUser.company_id == company_id)
            .filter(AdminUser.deleted_at.is_(None))
            .all()
        )

    def create(self, db: Session, *, obj_in: AdminUserCreate) -> AdminUser:
        db_obj = AdminUser(
            uuid=obj_in.uuid,
            email=obj_in.email,
            hashed_password=get_password_hash(obj_in.password),
            first_name=obj_in.first_name,
            last_name=obj_in.last_name,
            middle_name=obj_in.middle_name,
            company_id=obj_in.company_id,
            deleted_at=obj_in.deleted_at,
            role_id=obj_in.role_id,
            position=obj_in.position,
            phone=obj_in.phone,
            is_active=obj_in.is_active,
        )
        db.add(db_obj)
        db.flush()

        return db_obj

    def create_with_company(
        self, db: Session, *, obj_in: AdminUserCreate, company_id: str
    ) -> AdminUser:
        obj_in_data = jsonable_encoder(obj_in)
        db_obj = self.model(**obj_in_data, company_id=company_id)
        db.add(db_obj)
        db.flush()

        return db_obj

    def update(
        self, db: Session, *, db_obj: AdminUser, obj_in: Union[AdminUserUpdate, Dict[str, Any]],
    ) -> AdminUser:
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.dict(exclude_unset=True)
        if update_data.get("password"):
            hashed_password = get_password_hash(update_data["password"])
            del update_data["password"]
            update_data["hashed_password"] = hashed_password
        return super().update(db, db_obj=db_obj, obj_in=update_data)

    def update_password(
        self, db: Session, *, db_obj: AdminUser, obj_in: AdminUserUpdatePassword,
    ) -> AdminUser:
        user = db.query(AdminUser).filter(AdminUser.uuid == db_obj.uuid).first()

        user.hashed_password = get_password_hash(obj_in.password)
        db.flush()

        return user


    def delete(self, db: Session, *, email: str) -> AdminUser:
        user = (
            db.query(AdminUser)
            .filter(and_(AdminUser.email == email, AdminUser.deleted_at.is_(None),))
            .one()
        )
        user.deleted_at = datetime.datetime.now()
        user.is_active = False

        db.flush()

        return user

    def delete_company_users(
        self,
        db: Session,
        *,
        company_id: str,
        deleted_at: datetime.datetime = datetime.datetime.now(),
    ) -> List[AdminUser]:
        users = db.query(AdminUser).filter(AdminUser.company_id == company_id).all()
        for user in users:
            user.deleted_at = deleted_at
            user.is_active = False

        db.flush()

        return users

    def authenticate(self, db: Session, *, email: str, password: str) -> Optional[AdminUser]:
        user = self.get_by_email(db, email=email)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user


admin_user = CRUDAdminUser(AdminUser)
