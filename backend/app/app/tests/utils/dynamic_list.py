import copy
from datetime import datetime
from typing import Any, Dict, Optional, List

from sqlalchemy.orm import Session

from app import crud
from app.models import Company, Department, User
from app.schemas import DynamicListCreate
from app.tests.utils.utils import random_lower_string


def create_dynamic_list_v2(
    db: Session,
    company: Company,
    created_user: User,
    name: Optional[str] = None,
    description: Optional[str] = None,
    query: Optional[str] = None,
    is_query_ready: Optional[bool] = True,
    suspended_at: Optional[datetime] = None,
    highlight: Optional[Dict[str, Any]] = {},
    last_count: Optional[int] = 0,
    dbt_types: Optional[List[str]] = None,
    law_ids: Optional[List[int]] = None,
    regulation_ids: Optional[List[int]] = None,
) -> Department:
    dynamic_list = crud.dynamic_list.create(
        db=db,
        obj_in=DynamicListCreate(
            company_id=company.uuid,
            name=name if name is not None else random_lower_string(),
            description=description if description is not None else random_lower_string(),
            created_by=created_user.uuid,
            query=query,
            is_query_ready=is_query_ready,
            suspended_at=suspended_at,
            highlight=highlight,
            last_count=last_count,
            dbt_types=dbt_types,
            law_ids=law_ids,
            regulation_ids=regulation_ids,
        )
    )
    return copy.deepcopy(crud.dynamic_list.get_by_id(db, id=dynamic_list.id))
