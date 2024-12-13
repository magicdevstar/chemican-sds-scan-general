from app.crud.base import CRUDBase
from sqlalchemy.orm import Session
from typing import List
from app.models.sds_export_query import SdsExportQuery
from app.schemas.sds_export_query import (
    SdsExportQueryBase,
    SdsExportQueryCreate,
)


class CRUDSdsExportQuery(
    CRUDBase[
        SdsExportQuery,
        SdsExportQueryBase,
        SdsExportQueryCreate,
    ]
):
    def find_custom_queries(
        self, db: Session, *, company_id: str
    ) -> List[SdsExportQuery]:
        return (
            db.query(SdsExportQuery)
            .filter(
                SdsExportQuery.company_id == company_id,
                SdsExportQuery.deleted_at.is_(None),
            )
            .order_by(SdsExportQuery.sort.asc())
            .all()
        )


sds_export_query = CRUDSdsExportQuery(SdsExportQuery)
