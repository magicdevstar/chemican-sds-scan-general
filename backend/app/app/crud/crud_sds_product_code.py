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
        if self.get_by_content(db, obj_in.sds_id, obj_in.product_code):
            raise ValueError("product_code_duplicate")
        db_obj = SdsProductCode(
            uuid=obj_in.uuid,
            sds_id=obj_in.sds_id,
            product_code=obj_in.product_code,
        )
        db.add(db_obj)
        db.flush()
        return db_obj
    
    def update_bulk(self, db: Session, sds_id: str, obj_in: list[SdsProductCodeCreate]) -> None:
        try:
            if not db.is_active:
                raise RuntimeError("Database session is closed.")
            db.query(SdsProductCode).filter(SdsProductCode.sds_id == sds_id).delete()

            list_db_obj = [
                SdsProductCode(
                    uuid=obj_in_item.uuid,
                    sds_id=obj_in_item.sds_id,
                    product_code=obj_in_item.product_code,
                )
                for obj_in_item in obj_in
            ]
            db.add_all(list_db_obj)
            db.flush()
            db.commit()
        except Exception as e:
            db.rollback()
            print(f'Error occurred: {e}')

    def delete_all_by_sds_id(self, db: Session, sds_id: str) -> SdsProductCode:
        db.query(SdsProductCode).filter(SdsProductCode.sds_id == sds_id).delete()
        db.commit()
    
    def delete_by_sds_id(self, db: Session, sds_id: str) -> SdsProductCode:
        sds_product_code = db.query(SdsProductCode).filter(SdsProductCode.sds_id == sds_id).first()
        if sds_product_code:
            db.delete(sds_product_code)
        db.flush()
        return sds_product_code

    def delete(self, db: Session, uuid: str) -> SdsProductCode:
        sds_product_code = db.query(SdsProductCode).filter(SdsProductCode.uuid == uuid).first()
        if sds_product_code:
            db.delete(sds_product_code)
        db.flush()
        return sds_product_code

sds_product_code = CRUDSdsProductCode(SdsProductCode)