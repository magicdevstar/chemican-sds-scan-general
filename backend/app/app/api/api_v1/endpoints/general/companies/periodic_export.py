from typing import Any, List
from api.api_v1.endpoints.general.company import export_sds
from app import crud, schemas
from app.api import deps
from app.plugin.cloud_logger import CloudLogger
from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
    Body,
    HTTPException,
    Path,
    status,
)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse, Response
from sqlalchemy.orm import Session
from datetime import datetime
from constant.enum import PlanId, StatusId
from models.company import Company
from models.user import User
from schemas.company_periodic_export_setting import (
    GetCompanyPeriodicExportSettingResponse,
)
from utils.translator import Translator

router = APIRouter()
cloud_logger = CloudLogger()


@router.get("/settings", response_model=List[GetCompanyPeriodicExportSettingResponse])
def get_settings(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    _company: Company = Depends(deps.is_company_user),
    _current_user: User = Depends(deps.get_current_active_user),
):
    try:
        settings = crud.company_periodic_export_setting.get_by_company_id(
            db=db,
            company_id=company_id,
        )
        response = [
            GetCompanyPeriodicExportSettingResponse(
                id=setting.id,
                name=setting.name,
                description=setting.description,
                export_type=setting.export_type,
                export_file_format=setting.export_file_format,
                export_format=setting.export_format,
                export_character_code=setting.export_character_code,
                export_date="TODO",
                last_execute_at=setting.last_execute_at,
                next_execute_at=setting.next_execute_at,
                created_by=f"{setting.user.last_name} {setting.user.middle_name} {setting.user.first_name}",
                created_at=setting.created_at,
                enabled=True if setting.next_execute_at else False,
            )
            for setting in settings
        ]
        return response
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content="Internal Server Error",
        )


@router.post("/settings")
def create_setting():
    # TODO
    pass


@router.get("/settings/{id}")
def get_setting_detail():
    pass


@router.patch("/settings/{id}")
def update_setting():
    pass


@router.delete("/settings/{id}")
def delete_setting():
    pass


@router.patch("/execute")
async def execute_periodic_export(
    *,
    background_tasks: BackgroundTasks,
    db: Session = Depends(deps.get_db),
) -> Any:
    # TODO: API呼び出し元の整合性チェック

    now = datetime.now()
    try:
        schedules = crud.company_periodic_export_setting.find_schedules(
            db=db,
            next_execute_at=now,
        )
        if len(schedules) == 0:
            return Response()

        for schedule in schedules:
            company_id = schedule.company_id

            # TODO: userやcompanyがない、またはユーザーとCCユーザーの権限がなければ無効にする

            status_id_list = [StatusId.SECOND_CHECK_DONE]
            sdses = crud.sds.get_sdses(
                db,
                company_id=company_id,
                status_id_list=status_id_list,
                is_order_by_desc=True,
                limit=None,
            )
            sds_uuid_list = [to_export_sds.uuid for to_export_sds in sdses]

            response = export_sds(
                background_tasks,
                db,
                company_id,
                schedule.company.name,
                PlanId(schedule.company.plan_id).to_string(),
                schedule.user,
                sds_uuid_list,
                schedule.export_type,
                schedule.export_file_format,
                schedule.export_format,
                schedule.export_character_code,
            )
            # TODO update schedule and create log
            db.commit()

        return JSONResponse(content=jsonable_encoder({"result count": len(schedules)}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            content={"detail": "定期エスクスポート失敗"}, status_code=400
        )
