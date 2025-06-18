from datetime import datetime

from typing import List, Optional

from app.schemas.base import BaseSchema


class SdsEditHistoryDetailBase(BaseSchema):
    uuid: str
    sds_product_id: Optional[int] = None
    section: int
    edit_entity: str
    action: str
    raw_column_name: str
    column_name: str
    column_type: str
    before_value: Optional[str] = None
    after_value: Optional[str] = None
    value_prefix: Optional[str] = None


class SdsEditHistoryBase(BaseSchema):
    uuid: str
    user_id: str
    sds_id: str
    edited_at: datetime
    details: List[SdsEditHistoryDetailBase]


class SdsEditHistoryResponse(SdsEditHistoryBase):
    pass
