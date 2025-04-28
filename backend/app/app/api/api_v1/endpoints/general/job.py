import os
import jwt
from datetime import datetime, timedelta, timezone
from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app import crud
from app.api import deps
from app.api.api_v1.endpoints.general.companies.periodic_export import (
    get_next_export_date,
)
from app.api.api_v1.endpoints.general.companies.sdses_export import export_sds
from app.plugin.cloud_logger import CloudLogger
from app.constant.enum import PlanId, RoleId, StatusId
from app.schemas.company_periodic_export_log import CompanyPeriodicExportLogCreate
from app.schemas.company_periodic_export_setting import (
    UpdateNextExecuteAtCompanyPeriodicExportSetting,
)

router = APIRouter()
cloud_logger = CloudLogger()


@router.patch("/periodic_export/execute")
async def execute_periodic_export(
    *,
    authorization: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
    background_tasks: BackgroundTasks,
    db: Session = Depends(deps.get_db),
):
    """実行対象になっている定期エクスポート処理を行う

    本処理はCloud Run JobからJST基準のスケジュールで呼び出され、
    次回エクスポート日時がJST基準の現在時刻よりも過去のものを処理対象とする

    詳細な処理はperiodic_exportに移譲する
    """
    try:
        access_payload = {
            "token_type": "access_token",
            "project": os.environ["PROJECT_NAME"],
        }
        access_token = jwt.encode(
            access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
        )
        if authorization.credentials != access_token:
            return JSONResponse(
                content={"detail": "トークン不一致です"}, status_code=401
            )

        # チェック対象カラムがタイムゾーン情報なしのJST時刻なため、nowもそれに合わせる
        now = datetime.now(timezone(timedelta(hours=+9), "JST")).replace(tzinfo=None)

        setting_ids = crud.company_periodic_export_setting.find_ready_schedule_ids(
            db=db,
            next_execute_at=now,
        )
        cloud_logger.log("info", f"target periodic export setting ids: {setting_ids}")
        if len(setting_ids) == 0:
            cloud_logger.log("info", "result: No target data")
            return JSONResponse(
                status_code=200,
                content="No target data",
            )

        for setting_id in setting_ids:
            background_tasks.add_task(
                periodic_export_task, db, background_tasks, setting_id
            )

        result_message = (
            f"{now.strftime('%Y-%m-%d %H:%M:%S')} target count: {len(setting_ids)}"
        )
        cloud_logger.log("info", "result: " + result_message)
        return JSONResponse(content=jsonable_encoder({"result": result_message}))

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            content={"detail": "定期エスクスポート失敗"}, status_code=400
        )


def periodic_export_task(
    db: Session,
    background_tasks: BackgroundTasks,
    setting_id: int,
):
    """定期エクスポート処理を行う

    定期エクスポート設定の状態が以下の場合、設定を無効にする
    ・定期エクスポート設定に紐づく企業とユーザーが削除されている
    ・定期エクスポート設定を作成したユーザーの権限が管理者でない
    ・定期エクスポート設定を作成したユーザーのis_activeがFalse
    ・定期エクスポート設定の「CCで選択したユーザー」に権限が「ダウンロード閲覧者」未満のものがある
    ・定期エクスポート設定の「CCで選択したユーザー」にis_activeがFalseのものがある

    エクスポート処理が正常に呼び出せた場合、ログを保存する
    """
    logger = CloudLogger()
    try:
        setting = crud.company_periodic_export_setting.get_by_id(db=db, id=setting_id)
        if setting is None:
            logger.log(
                "error",
                f"error! periodic export setting not found. setting_id: {setting_id}",
            )
            return
        company_id = setting.company_id

        # 設定の作成ユーザーをチェック
        if (
            setting.company is None
            or setting.user is None
            or setting.user.role_id not in RoleId.get_user_admin()
            or setting.user.is_active == False
        ):
            crud.company_periodic_export_setting.disable(
                db=db, id=setting.id, company_id=company_id
            )
            db.commit()
            logger.log(
                "info",
                f"invalid user: periodic export setting disabled. setting_id: {setting_id}",
            )
            return

        # CCユーザーをチェック
        cc_user_ids = []
        if setting.cc_user_ids is not None and len(setting.cc_user_ids) > 0:
            cc_user_ids = [
                user_id.strip()
                for user_id in setting.cc_user_ids.split(",")
                if not user_id.strip() == ""
            ]
        cc_users = []
        if len(cc_user_ids) > 0:
            cc_users = crud.company.get_company_users_by_user_ids(
                db=db, company_id=company_id, user_ids=cc_user_ids
            )
            if len(cc_user_ids) != len(cc_users):
                crud.company_periodic_export_setting.disable(
                    db=db, id=setting.id, company_id=company_id
                )
                db.commit()
                logger.log(
                    "info",
                    f"cc_user mismatch: periodic export setting disabled. setting_id: {setting_id}",
                )
                return
            is_invalid_cc_user = False
            for cc_user in cc_users:
                if (
                    cc_user.role_id < RoleId.USER_DOWNLOADABLE_VIEWER
                    or cc_user.is_active == False
                ):
                    is_invalid_cc_user = True
                    break
            if is_invalid_cc_user:
                crud.company_periodic_export_setting.disable(
                    db=db, id=setting.id, company_id=company_id
                )
                db.commit()
                logger.log(
                    "info",
                    f"invalid cc_user: periodic export setting disabled. setting_id: {setting_id}",
                )
                return

        # エクスポート処理の呼び出し
        sds_ids = crud.sds.get_sds_ids_for_export(
            db,
            company_id=company_id,
            status_id_list=[StatusId.SECOND_CHECK_DONE],
            is_order_by_desc=True,
        )
        sds_uuid_list = [sds_id for sds_id in sds_ids]
        error_message = export_sds(
            background_tasks,
            db,
            company_id,
            setting.company.name,
            PlanId(setting.company.plan_id).to_string(),
            setting.user.uuid,
            setting.user.first_name,
            setting.user.last_name,
            setting.user.email,
            sds_uuid_list,
            setting.export_type,
            setting.export_file_format,
            setting.export_format,
            setting.export_character_code,
            cc_emails=[user.email for user in cc_users],
        )

        now = datetime.now(timezone.utc)
        next_export_date = get_next_export_date(
            setting.export_time,
            setting.export_frequency,
            setting.export_date_pattern,
            setting.export_day_of_week,
        )
        setting_in = UpdateNextExecuteAtCompanyPeriodicExportSetting(
            next_execute_at=next_export_date,
            last_execute_at=now,
        )
        crud.company_periodic_export_setting.update(
            db, db_obj=setting, obj_in=setting_in
        )

        log_in = CompanyPeriodicExportLogCreate(
            company_periodic_export_setting_id=setting.id,
            company_id=company_id,
            execute_at=now,
            error=error_message,
        )
        crud.company_periodic_export_log.create(db, obj_in=log_in)
        db.commit()
    except Exception as e:
        db.rollback()
        logger.log("error", f"Periodic export failed! setting_id: {setting_id}\n{e}")
