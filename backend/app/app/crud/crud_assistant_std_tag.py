import datetime
from typing import Any, Dict, List, Optional
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.assistant_sds_tag import SdsTag
from app.schemas.assistant_sds_tag import SdsTagCreate, SdsTagUpdate

class CRUDAssistantSdsTag(CRUDBase[SdsTag, SdsTagCreate, SdsTagUpdate]):

    def create_bulk(self, db: Session, *, list_obj_in: list[SdsTagCreate]) -> list[SdsTag]:
        list_obj_in = [
          SdsTag(
            company_id=obj_in.company_id,
            sds_id=obj_in.sds_id,
            tag_id=obj_in.tag_id,
            active=obj_in.active,
          )
          for obj_in in list_obj_in
        ]
      
        db.add_all(list_obj_in)
        db.flush()

        return list_obj_in

sdsTag = CRUDAssistantSdsTag(SdsTag)
