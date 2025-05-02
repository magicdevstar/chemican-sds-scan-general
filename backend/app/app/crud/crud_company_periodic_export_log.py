from app.crud.base import CRUDBase
from app.models.company_periodic_export_log import CompanyPeriodicExportLog
from app.schemas.company_periodic_export_log import (
    CompanyPeriodicExportLogBase,
    CompanyPeriodicExportLogCreate,
)


class CRUDCompanyPeriodicExportLog(
    CRUDBase[
        CompanyPeriodicExportLog,
        CompanyPeriodicExportLogBase,
        CompanyPeriodicExportLogCreate,
    ]
):
    pass

company_periodic_export_log = CRUDCompanyPeriodicExportLog(CompanyPeriodicExportLog)
