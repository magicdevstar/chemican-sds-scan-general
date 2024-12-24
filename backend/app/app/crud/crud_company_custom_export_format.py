from app.crud.base import CRUDBase
from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.company_custom_export_format import CompanyCustomExportFormat
from app.schemas.company_custom_export_format import (
    CompanyCustomExportFormatBase,
    CompanyCustomExportFormatCreate,
)


class CRUDCompanyCustomExportFormat(
    CRUDBase[
        CompanyCustomExportFormat,
        CompanyCustomExportFormatBase,
        CompanyCustomExportFormatCreate,
    ]
):
    def find_custom_queries(
        self, db: Session, *, company_id: str
    ) -> List[CompanyCustomExportFormat]:
        return (
            db.query(CompanyCustomExportFormat)
            .filter(
                CompanyCustomExportFormat.company_id == company_id,
                CompanyCustomExportFormat.deleted_at.is_(None),
            )
            .order_by(CompanyCustomExportFormat.sort.asc())
            .all()
        )

    def get_by_export_format(
        self, db: Session, *, company_id: str, export_format: str
    ) -> Optional[CompanyCustomExportFormat]:
        return (
            db.query(CompanyCustomExportFormat)
            .filter(
                CompanyCustomExportFormat.company_id == company_id,
                CompanyCustomExportFormat.export_format == export_format,
                CompanyCustomExportFormat.deleted_at.is_(None),
            )
            .first()
        )

company_custom_export_format = CRUDCompanyCustomExportFormat(CompanyCustomExportFormat)
