from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

from app.constant.enum import  StatusId
from app.crud.base import CRUDBase
from app.libs.query import generateRegex
from app.models.dynamic_list_result import DynamicListResult
from app.models import (Sds, SdsDepartment, SdsProduct, SdsTag, MRegulation, SdsSection3Material, SdsSection3Cas, SdsSection15, MLaw)
from app.schemas.dynamic_list_result import (DynamicListResultCreate,
                                             DynamicListResultUpdate)
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session, joinedload, subqueryload
from sqlalchemy import desc, func, or_, and_

def parse_date(date_string):
    if date_string:
        return datetime.strptime(date_string, "%Y-%m-%d")
    return None

def filter_by_date(query, field, start_date, end_date):
    if start_date:
        query = query.filter(field >= start_date)
    if end_date:
        query = query.filter(field <= end_date)
    return query

class CRUDDynamicListResult(
    CRUDBase[DynamicListResult, DynamicListResultCreate, DynamicListResultUpdate]
):
    def get_by_id(self, db: Session, *, id: int) -> Optional[DynamicListResult]:
        data = (
            db.query(DynamicListResult)
            .filter(DynamicListResult.id == id)
            .filter(DynamicListResult.deleted_at.is_(None))  # noqa
            .first()
        )
        return data

    def get_multi_by_dynamic_list_id_and_company_id(
        self,
        db: Session,
        dynamic_list_id: int,
        company_id: str,
    ) -> List[DynamicListResult]:
        return (
            db.query(DynamicListResult)
            .options(
                joinedload(DynamicListResult.sds).joinedload(Sds.dynamic_list_result),
                joinedload(DynamicListResult.sds).subqueryload(Sds.created_user),
                joinedload(DynamicListResult.sds).joinedload(Sds.sds_products),
                joinedload(DynamicListResult.sds).subqueryload(Sds.departments),
                joinedload(DynamicListResult.sds).joinedload(Sds.tags),
            )
            .filter(
                DynamicListResult.dynamic_list_id == dynamic_list_id,
                DynamicListResult.company_id == company_id,
                DynamicListResult.deleted_at.is_(None)
                
            )
            .order_by(DynamicListResult.created_at.desc())
            .all()
        )
    
    def get_uuid_by_keywords(
            self,
            db: Session,
            *,
            keyword_list: List[str],
    ):
        common_uuid_list = set()
        for i, keyword in enumerate(keyword_list):
            sds_uuid_list = set()

            sds_list_from_sds = db.query(Sds).filter(
                (func.lower(Sds.name)).regexp_match(generateRegex(keyword))).all()
            for sds in sds_list_from_sds:
                sds_uuid_list.add(sds.uuid)

            sds_list_from_sds_product = db.query(SdsProduct.sds_id).filter(func.lower(SdsProduct.name).regexp_match(generateRegex(keyword))).all()  # noqa
            for product in sds_list_from_sds_product:
                sds_uuid_list.add(product.sds_id)

            sds_list_from_material = db.query(SdsSection3Material.sds_id).filter(func.lower(SdsSection3Material.material_name).regexp_match(generateRegex(keyword))).all()  # noqa
            for material in sds_list_from_material:
                sds_uuid_list.add(material.sds_id)

            sds_list_cas = db.query(SdsSection3Cas.sds_id).filter(func.lower(SdsSection3Cas.cas_number).regexp_match(generateRegex(keyword))).all()  # noqa
            for cas in sds_list_cas:
                sds_uuid_list.add(cas.sds_id)

            law_id_row_list = db.query(MLaw.id).filter(func.lower(
                MLaw.name).regexp_match(generateRegex(keyword))).all()
            law_ids = set(x.id for x in law_id_row_list)
            regulation_id_row_list = (db.query(MRegulation.id)
                                        .filter(func.lower(MRegulation.name).regexp_match(generateRegex(keyword))).all())
            regulation_ids = set(x.id for x in regulation_id_row_list)
            sds_list_from_section15 = (db.query(SdsSection15.sds_id)
                                        .filter(or_(SdsSection15.law_id.in_(law_ids),
                                                    SdsSection15.regulation1_id.in_(
                                                        regulation_ids),
                                                    SdsSection15.regulation2_id.in_(
                                                        regulation_ids),
                                                    SdsSection15.regulation3_id.in_(
                                                        regulation_ids),
                                                    SdsSection15.regulation4_id.in_(
                                                        regulation_ids),
                                                    SdsSection15.regulation5_id.in_(regulation_ids)))
                                        .all())
            for item in sds_list_from_section15:
                sds_uuid_list.add(item.sds_id)

            if i == 0:
                common_uuid_list |= sds_uuid_list
            else:
                common_uuid_list &= sds_uuid_list

        return common_uuid_list

    def get_multi_by_dynamic_list_id_and_condition(
        self,
        db: Session,
        dynamic_list_id: int,
        company_id: str,
        keyword_list: list[str],
        order_by_name: str = "",
        order_by_revised_at: str = "",
        order_by_created_at: str = "",
        order_by_updated_at: str = "",
        pdf_name: str = "",
        product_name:str = "",
        cause:str = "",
        note:str = "",
        revised_at_start_date: str = "",
        revised_at_end_date: str = "",
        created_at_start_date: str = "",
        created_at_end_date: str = "",
        updated_at_start_date: str = "",
        updated_at_end_date: str = "",
        status_id_list: list[int] = StatusId.to_list(),
        user_id_list: list[str] = [],
        department_id_list: list[str] = [],
        tag_id_list: list[int] = [],
        is_new: bool = 0,
    ) -> List[DynamicListResult]:
        
        common_uuid_list_by_keyword = set()
        if keyword_list:
            common_uuid_list_by_keyword = self.get_uuid_by_keywords(db, keyword_list=keyword_list)
        if tag_id_list:
            common_uuid_list_by_tag = db.query(SdsTag.sds_id).filter(SdsTag.tag_id.in_(tag_id_list)).all()
            common_uuid_list_by_tag = set(x.sds_id for x in common_uuid_list_by_tag)
            common_uuid_list_by_keyword = self.get_uuid_by_keywords(db, keyword_list=keyword_list)
        query = (
            db.query(DynamicListResult)
            .join(Sds, DynamicListResult.sds_id == Sds.uuid)
             .options(
                joinedload(DynamicListResult.sds).joinedload(Sds.dynamic_list_result),
                joinedload(DynamicListResult.sds).subqueryload(Sds.created_user),
                joinedload(DynamicListResult.sds).joinedload(Sds.sds_products),
                joinedload(DynamicListResult.sds).subqueryload(Sds.departments),
                joinedload(DynamicListResult.sds).joinedload(Sds.tags),
            )
            .filter(
                DynamicListResult.dynamic_list_id == dynamic_list_id,
                DynamicListResult.company_id == company_id,
                DynamicListResult.deleted_at.is_(None),
            )
        )

        if status_id_list:
            query = query.filter(Sds.status_id.in_(status_id_list))

        if user_id_list:
            query = query.filter(Sds.created_by.in_(user_id_list))

        if keyword_list:
            query = query.filter(DynamicListResult.sds_id.in_(common_uuid_list_by_keyword))

        if pdf_name:
            query = query.filter(func.lower(Sds.name).ilike(f"%{pdf_name}%"))
        if product_name:
            query = query.join(SdsProduct, SdsProduct.sds_id == DynamicListResult.sds_id)
            query = query.filter(SdsProduct.name.ilike(f"%{product_name}%"))
        if cause:
            query = query.filter(func.lower(DynamicListResult.cause).ilike(f"%{cause}%"))
        if note:
            query = query.filter(func.lower(DynamicListResult.note).ilike(f"%{note}%"))

        revised_at_start_date = parse_date(revised_at_start_date)
        revised_at_end_date = parse_date(revised_at_end_date)
        created_at_start_date = parse_date(created_at_start_date)
        created_at_end_date = parse_date(created_at_end_date)
        updated_at_start_date = parse_date(updated_at_start_date)
        updated_at_end_date = parse_date(updated_at_end_date)

        query = filter_by_date(query, Sds.revised_at, revised_at_start_date, revised_at_end_date)
        query = filter_by_date(query, Sds.created_at, created_at_start_date, created_at_end_date)
        query = filter_by_date(query, DynamicListResult.updated_at, updated_at_start_date, updated_at_end_date)

        if tag_id_list:
            query = query.filter(Sds.uuid.in_(common_uuid_list_by_tag))

        if department_id_list:
            query = query.join(SdsDepartment, and_(SdsDepartment.sds_id == Sds.uuid, SdsDepartment.department_id.in_(department_id_list)))

        if is_new:
            time_delta = timedelta(days=14)
            cutoff_time = datetime.now() - time_delta
            query = query.filter(DynamicListResult.created_at >= cutoff_time)

        if order_by_name:
            if order_by_name == "asc":
                query = query.order_by(Sds.name.asc())
            elif order_by_name == "desc":
                query = query.order_by(Sds.name.desc())

        if order_by_revised_at:
            if order_by_revised_at == "asc":
                query = query.order_by(Sds.revised_at.asc())
            elif order_by_revised_at == "desc":
                query = query.order_by(Sds.revised_at.desc())

        if order_by_created_at:
            if order_by_created_at == "asc":
                query = query.order_by(Sds.created_at.asc())
            elif order_by_created_at == "desc":
                query = query.order_by(Sds.created_at.desc())

        if order_by_updated_at:
            if order_by_updated_at == "asc":
                query = query.order_by(DynamicListResult.updated_at.asc())
            elif order_by_updated_at == "desc":
                query = query.order_by(DynamicListResult.updated_at.desc())

        query = query.order_by(DynamicListResult.created_at.desc())


        return query.all()

    def get_dynamic_list_result_count_by_list_id(self, db: Session, dynamic_list_id: int, company_id: str) -> int:
        return db.query(DynamicListResult).filter(DynamicListResult.dynamic_list_id == dynamic_list_id, DynamicListResult.company_id == company_id, DynamicListResult.deleted_at.is_(None)).count()

    def get_latest_update_by_list_id(self, db: Session, dynamic_list_id: int, company_id: str) -> Optional[datetime]:
        result = db.query(DynamicListResult).filter(DynamicListResult.dynamic_list_id == dynamic_list_id,
                                                    DynamicListResult.company_id == company_id).order_by(DynamicListResult.created_at.desc()).first()
        if result:
            return result.created_at
        return None

    def get_by_dynamic_list_id_and_sds_id(self, db: Session, dynamic_list_id: int, sds_id: str, show_deleted_at: bool = False) -> Optional[DynamicListResult]:
        query = db.query(DynamicListResult).filter(
            DynamicListResult.dynamic_list_id == dynamic_list_id, DynamicListResult.sds_id == sds_id)
        if show_deleted_at is False:
            query = query.filter(DynamicListResult.deleted_at.is_(None))
        return query.first()

    def update(
        self,
        db: Session,
        *,
        db_obj: DynamicListResult,
        obj_in: Dict[str, Any]
    ) -> DynamicListResult:
        obj_data = jsonable_encoder(db_obj)
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.dict(exclude_unset=True)
        for field in obj_data:
            if field in update_data:
                setattr(db_obj, field, update_data[field])
        db.add(db_obj)
        db.flush()

        return db_obj

    def delete(self, db: Session, *, id: int) -> DynamicListResult:
        obj = db.query(DynamicListResult).filter(
            DynamicListResult.id == id).first()
        obj.deleted_at = datetime.now()
        db.flush()

        return obj

    def get_all_by_dynamic_list_id(self, db: Session, dynamic_list_id: int) -> List[DynamicListResult]:
        return db.query(DynamicListResult).filter(DynamicListResult.dynamic_list_id == dynamic_list_id).all()

    def count(self, db: Session, *, company_id: Optional[str] = None) -> int:
        if company_id is None:
            return db.query(DynamicListResult).filter(DynamicListResult.deleted_at.is_(None)).count()
        else:
            return (
                db.query(DynamicListResult)
                .filter(DynamicListResult.company_id == company_id)
                .filter(DynamicListResult.deleted_at.is_(None))
                .count()
            )


dynamic_list_result = CRUDDynamicListResult(DynamicListResult)
