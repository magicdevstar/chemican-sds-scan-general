from typing import Any

from app import crud
from app.api import deps
from app.constant.enum import StatusId
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.sds import SdsReanalysis, SdsUpdateStatusId
from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


@router.post("/{sds_id}/reanalysis", response_model=str)
def reanalysis(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_reanalysis_obj_in: SdsReanalysis,
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_sds_request_permission),
) -> Any:
    try:
        sds = crud.sds.get_sds(
            db=db,
            uuid=sds_id,
            has_assistant_log=True,
            has_assistant_log_cross_check=True,
        )

        if sds is None or sds.status_id is None:
            return JSONResponse(
                content={"detail": "不正なリクエストです"},
                status_code=400,
            )

        if sds.company_id != current_user.company_id:
            return JSONResponse(
                content={"detail": "企業が一致しません"},
                status_code=400,
            )

        if (
            sds.status_id != StatusId.SECOND_CHECK_DONE and
            sds.status_id != StatusId.PROCESSED and # MEMO: 現在使われていないステータス
            sds.status_id != StatusId.COMPLETED and # MEMO: 現在使われていないステータス
            sds.status_id != StatusId.ERROR_RECONFIRMATION
        ):
            return JSONResponse(
                content={"detail": "リクエストできないステータスです"},
                status_code=400,
            )

        # 要確認の再データ化依頼は、前の作業者に差し戻す
        if sds.status_id == StatusId.ERROR_RECONFIRMATION:
            crud.sds.update_sds_status_id(
                db=db,
                sds_id=sds.uuid,
                obj_in=SdsUpdateStatusId(status_id=StatusId.FIRST_CHECK_PROCESSING),
            )
        else:
            for log in sds.assistant_logs:
                crud.assistant_log.delete(db=db, id=log.id)

            for cross_check_log in sds.assistant_log_cross_checks:
                crud.assistant_log_cross_check.delete(db=db, id=cross_check_log.id)

            crud.sds.update_sds_status_id(
                db=db,
                sds_id=sds.uuid,
                obj_in=SdsUpdateStatusId(status_id=StatusId.ASSORT),
            )

        crud.user_reanalysis_comment.create(
            db=db,
            obj_in={
                "user_id": current_user.uuid,
                "sds_id": sds.uuid,
                "comment": sds_reanalysis_obj_in.comment,
            },  # type: ignore
        )

        db.commit()

        res = "reanalysis done"
        return res

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)