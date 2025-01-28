import datetime
from sqlalchemy import and_
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models import SdsAttachment
from app.schemas.sds_attachment import SdsAttachmentCreate, SdsAttachmentUpdate

class CRUDSdsAttachment(CRUDBase[SdsAttachment, SdsAttachmentCreate, SdsAttachmentUpdate]):
    def get(self, db: Session, uuid: str):
        return db.query(SdsAttachment).filter(SdsAttachment.uuid == uuid).filter(SdsAttachment.deleted_at.is_(None)).first()

    def get_by_sds_id(self, db: Session, sds_id: str):
        return db.query(SdsAttachment).filter(SdsAttachment.sds_id == sds_id).filter(SdsAttachment.deleted_at.is_(None)).all()

    def create_sds_attachment(self, db: Session, *, obj_in: SdsAttachmentCreate) -> SdsAttachment:
        db_obj = SdsAttachment(
            uuid=obj_in.uuid,
            sds_id=obj_in.sds_id,
            name=obj_in.name,
            mime_type=obj_in.mime_type
        )
        db.add(db_obj)
        db.flush()
        db.commit()
        return db_obj

    def delete(self, db: Session, uuid: str) -> SdsAttachment:
        sds_attachment = db.query(SdsAttachment).filter(SdsAttachment.uuid == uuid).first()
        sds_attachment.deleted_at = datetime.datetime.now()
        db.flush()
        return sds_attachment

sds_attachment = CRUDSdsAttachment(SdsAttachment)
