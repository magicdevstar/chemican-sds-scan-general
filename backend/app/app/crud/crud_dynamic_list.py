from datetime import datetime
from typing import List, Optional, TypedDict

from app.crud.base import CRUDBase
from app.models.dynamic_list import DynamicList
from app.models.dynamic_list_result import DynamicListResult
from app.models.sds import Sds
from app.schemas.dynamic_list import DynamicListCreate, DynamicListUpdate
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import case, desc, func, and_


class UpdateDynamicListDict(TypedDict):
    id: int
    suspended_at: Optional[datetime]


class CRUDDynamicList(CRUDBase[DynamicList, DynamicListCreate, DynamicListUpdate]):  # noqa E501
    def create(self, db: Session, *, obj_in: DynamicListCreate) -> DynamicList:
        db_obj = DynamicList(
            company_id=obj_in.company_id,
            name=obj_in.name,
            description=obj_in.description,
            query=obj_in.query,
            is_query_ready=obj_in.is_query_ready,
            highlight=obj_in.highlight,
            created_by=obj_in.created_by,
            last_count=obj_in.last_count,
        )
        db.add(db_obj)
        db.flush()

        return db_obj

    def get_by_id(self, db: Session, *, id: int) -> Optional[DynamicList]:
        data = (
            db.query(DynamicList)
            .filter(DynamicList.id == id)
            .filter(DynamicList.deleted_at.is_(None))  # noqa
            .first()
        )
        return data

    def get_by_ids_and_company_id(self, db: Session, *, ids: List[int], company_id: str) -> List[DynamicList]:
        data = (
            db.query(DynamicList)
            .filter(DynamicList.id.in_(ids))
            .filter(DynamicList.company_id == company_id)
            .filter(DynamicList.deleted_at.is_(None))
            .all()
        )
        return data

    def get_multi(self, db: Session, *, limit: Optional[int] = None, skip: Optional[int] = None) -> list[
        DynamicList]:  # noqa E501
        query = (
            db.query(DynamicList)
            .filter(DynamicList.deleted_at.is_(None))
            .options(joinedload(DynamicList.company))  # noqa
            .options(joinedload(
                DynamicList.dynamic_list_result
                .join(Sds, DynamicListResult.sds_id == Sds.uuid)
                .options(
                    joinedload(DynamicListResult.sds).joinedload(Sds.dynamic_list_result),
                    joinedload(DynamicListResult.sds).subqueryload(Sds.created_user),
                    joinedload(DynamicListResult.sds).joinedload(Sds.sds_products),
                    joinedload(DynamicListResult.sds).subqueryload(Sds.departments),
                    joinedload(DynamicListResult.sds).joinedload(Sds.tags),
                ).all()
            ))  # noqa
        )

        if skip is not None:
            query = query.offset(skip)
        if limit is not None:
            query = query.limit(limit)

        data = query.all()
        return data

    def get_multi_by_company_id(
        self,
        db: Session,
        *,
        company_id: str,
        limit: int,
        skip: int,
        show_all: bool = True,
    ) -> list[DynamicList]:
        query = (
            db.query(DynamicList)
            .filter(DynamicList.company_id == company_id)
            .filter(DynamicList.deleted_at.is_(None))  # noqa
            .options(joinedload(DynamicList.company))
            .options(joinedload(DynamicList.created_user))
        )

        if not show_all:
            query = query.filter(DynamicList.suspended_at.is_(None))
            query = query.filter(DynamicList.is_query_ready.is_(True))

        query = query.order_by(
                # TODO confirm if these are necessary
                # desc(DynamicList.suspended_at),
                # desc(DynamicList.is_query_ready),
                # desc(DynamicList.updated_at),
                # desc(DynamicList.created_at),
                # desc(DynamicList.total),
                desc(DynamicList.is_new),
                desc(DynamicList.new_sds_count),
            ).offset(skip).limit(limit)

        data = query.all()
        return data

    # 動的リスト（親）は物理削除した方がいいかも
    def delete(self, db: Session, *, id: int) -> Optional[DynamicList]:
        obj = db.query(DynamicList).get(id)
        db.delete(obj)
        db_obj = db.commit()
        return db_obj

    def count(self, db: Session, *, company_id: Optional[str] = None) -> int:
        if company_id is None:
            return db.query(DynamicList).filter(DynamicList.deleted_at.is_(None)).count()  # noqa E501
        else:
            return (
                db.query(DynamicList)
                .filter(DynamicList.company_id == company_id)
                .filter(DynamicList.deleted_at.is_(None))
                .count()
            )

    def bulk_update(self, db: Session, *, list: List[UpdateDynamicListDict]):
        db.bulk_update_mappings(DynamicList, list)
        db.flush()


dynamic_list = CRUDDynamicList(DynamicList)
