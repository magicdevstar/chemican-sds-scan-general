from pydantic import BaseModel
from datetime import datetime, timezone
from typing import Optional

class DynamicListVersionCreate(BaseModel):
    dynamic_list_id: int
    version_name: str
    updated_company_id: str
    updated_user_id: str
    update_content: Optional[str] = None
    created_at: datetime = datetime.now(timezone.utc)
    updated_at: datetime = datetime.now(timezone.utc)

class DynamicListVersionUpdate(DynamicListVersionCreate):
    pass

class ReadDynamicListVersion(DynamicListVersionCreate):
    id: int