import datetime
from sqlalchemy import and_
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models import SdsProductCode
from app.schemas.sds_product_code import SdsProductCodeCreate, SdsProductCodeUpdate

class CRUDSdsProductCode(CRUDBase[SdsProductCode, SdsProductCodeCreate, SdsProductCodeUpdate]):
    def get_by_sds_id(self, db: Session, sds_id: str):
        return db.query(SdsProductCode).filter(SdsProductCode.sds_id == sds_id).all()

    def get_by_content(sef, db: Session, sds_id: str, content: str):
        return db.query(SdsProductCode).filter(
            and_(
                SdsProductCode.sds_id == sds_id,
                SdsProductCode.product_code == content
                )
        ).first()

    def create_sds_product_code(self, db: Session, *, obj_in: SdsProductCodeCreate) -> SdsProductCode:
        db_obj = SdsProductCode(
            uuid=obj_in.uuid,
            sds_id=obj_in.sds_id,
            product_code=obj_in.product_code,
        )
        db.add(db_obj)
        db.commit()
        return db_obj
    
    def update_bulk(self, db: Session, *, sds_id: str, obj_in: list[SdsProductCodeCreate]) -> None:
        existing_codes = db.query(SdsProductCode).filter(SdsProductCode.sds_id == sds_id).all()
        existing_codes_dict = {code.product_code: code for code in existing_codes}

        for obj in obj_in:
            if obj.product_code in existing_codes_dict:
                existing_code = existing_codes_dict[obj.product_code]
                existing_code.uuid = obj.uuid
                existing_code.sds_id = obj.sds_id
                existing_code.product_code = obj.product_code
            else:
                db_obj = SdsProductCode(
                    uuid=obj.uuid,
                    sds_id=obj.sds_id,
                    product_code=obj.product_code,
                )
                db.add(db_obj)

        db.commit()

    def delete_all_by_sds_id(self, db: Session, sds_id: str) -> SdsProductCode:
        db.query(SdsProductCode).filter(SdsProductCode.sds_id == sds_id).delete()
        db.commit()
    
    def delete_by_sds_id(self, db: Session, sds_id: str) -> SdsProductCode:
        sds_product_code = db.query(SdsProductCode).filter(SdsProductCode.sds_id == sds_id).first()
        if sds_product_code:
            db.delete(sds_product_code)
            db.commit()
        return sds_product_code

    def delete(self, db: Session, uuid: str) -> SdsProductCode:
        sds_product_code = db.query(SdsProductCode).filter(SdsProductCode.uuid == uuid).first()
        if sds_product_code:
            db.delete(sds_product_code)
            db.commit()
        return sds_product_code

sds_product_code = CRUDSdsProductCode(SdsProductCode)