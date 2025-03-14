from sqlalchemy.orm import Session
from sqlalchemy import func  
from datetime import datetime, date, timedelta  
from app.crud.base import CRUDBase
from app.models.bulk_download_log import BulkDownloadLog
from app.schemas.bulk_download_log import BulkDownloadLogCreate, BulkDownloadLogUpdate

class CRUDBulkDownloadLog(CRUDBase[BulkDownloadLog, BulkDownloadLogCreate, BulkDownloadLogUpdate]):
    def create(self, db: Session, *, obj_in: BulkDownloadLogCreate) -> BulkDownloadLog:
        try:
            db_obj = BulkDownloadLog(company_id=obj_in.company_id)
            db.add(db_obj)
            db.flush()
            db.commit()
            return db_obj
        except Exception as e:
            db.rollback()
            raise e

    def count_log(self, db: Session, *, company_id: str = "", month: str = None, year: str = None) -> int:
        if month is None and year is None:  
            now = datetime.now()  
            month = now.month  
            year = now.year 

        first_day_of_month = date(year=int(year), month=int(month), day=1)  
        last_day_of_month = first_day_of_month + timedelta(days=32)  
        last_day_of_month = last_day_of_month.replace(day=1) - timedelta(days=1)

        query = db.query(func.count(BulkDownloadLog.id)).filter(  
            BulkDownloadLog.company_id == company_id,  
            BulkDownloadLog.created_at >= first_day_of_month,  
            BulkDownloadLog.created_at <= last_day_of_month  
        )  
        
        count = query.scalar() 
        return count  


bulk_download_log = CRUDBulkDownloadLog(BulkDownloadLog)