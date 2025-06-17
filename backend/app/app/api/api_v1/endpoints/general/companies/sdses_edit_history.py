from typing import Any, List

from app import crud, schemas
from app.api import deps
from app.constant.enum import StatusId
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.models import SdsEditHistory, SdsEditHistoryDetail
from app.schemas.sds_edit_history import (
    SdsEditHistoryDetailBase,
    SdsEditHistoryResponse,
)
from app.utils.i18n_middleware import current_locale  # Import the context variable
from app.utils.translator import Translator
from fastapi import APIRouter, Depends, status
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session


router = APIRouter()
cloud_logger = CloudLogger()


@router.get(
    "",
    response_model=List[schemas.sds_edit_history.SdsEditHistoryResponse],
)
def get_edit_histories(
    *,
    db: Session = Depends(deps.get_db),
    _company_id: str = "",
    sds_id: str = "",
    current_user: User = Depends(deps.get_current_active_user),
    _company=Depends(deps.is_company_user),
    _client_ip=Depends(deps.is_whitelist_ip),
    is_active_sds_edit_history_feature=Depends(deps.is_active_sds_edit_history_feature),
) -> Any:
    try:
        sds = crud.sds.get_sds(
            db=db,
            uuid=sds_id,
        )
        if not is_active_sds_edit_history_feature:
            return JSONResponse(
                content={"detail": Translator.t("messages.incorrect_request")},
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        if sds is None or sds.status_id is None:
            return JSONResponse(
                content={"detail": Translator.t("messages.incorrect_request")},
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        if sds.company_id != current_user.company_id:
            return JSONResponse(
                content={"detail": Translator.t("messages.company_mismatch_error")},
                status_code=status.HTTP_400_BAD_REQUEST,
            )

        sds_edit_histories: List[SdsEditHistory] = crud.sds_edit_history.get_by_sds_id(
            db=db, sds_id=sds_id
        )
        lang = current_locale.get()
        res = []
        for sds_edit_history in sds_edit_histories:
            details = []
            for detail in sds_edit_history.details:
                history_detail: SdsEditHistoryDetail = detail
                details.append(
                    SdsEditHistoryDetailBase(
                        uuid=history_detail.uuid,
                        sds_product_id=history_detail.sds_product_id,
                        section=history_detail.section,
                        edit_entity=history_detail.edit_entity,
                        action=history_detail.action,
                        raw_column_name=history_detail.column_name,
                        column_name=history_detail.column_name_from_locale(lang),
                        column_type=history_detail.column_type,
                        before_value=history_detail.before_value_from_locale(lang),
                        after_value=history_detail.after_value_from_locale(lang),
                        value_prefix=history_detail.value_prefix_from_locale(lang),
                    )
                )
            res.append(
                SdsEditHistoryResponse(
                    uuid=sds_edit_history.uuid,
                    user_id=sds_edit_history.user_id,
                    sds_id=sds_edit_history.sds_id,
                    edited_at=sds_edit_history.edited_at,
                    details=details,
                )
            )
        return JSONResponse(content=jsonable_encoder(res))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content=Translator.t("messages.bad_request"),
        )
