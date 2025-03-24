import os
from zoneinfo import ZoneInfo
import jwt
import re
from datetime import datetime, timedelta, timezone
from dateutil.relativedelta import relativedelta
from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
    HTTPException,
    status,
)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session
from typing import List, Optional

from app import crud
from app.api import deps
from app.api.api_v1.endpoints.general.companies.sdses_export import export_sds
from app.plugin.cloud_logger import CloudLogger
from app.constant.enum import PlanId, RoleId, StatusId
from app.models.company import Company
from app.models.company_periodic_export_setting import CompanyPeriodicExportSetting
from app.models.user import User
from app.schemas.base import BaseSchema
from app.schemas.company_periodic_export_log import CompanyPeriodicExportLogCreate
from app.schemas.company_periodic_export_setting import (
    CompanyPeriodicExportSettingCreate,
    CompanyPeriodicExportSettingUpdate,
    CreateCompanyPeriodicExportSettingBody,
    GetCompanyPeriodicExportSettingDetailResponse,
    GetCompanyPeriodicExportSettingResponse,
    UpdateCompanyPeriodicExportSettingBody,
    UpdateNextExecuteAtCompanyPeriodicExportSetting,
)
from app.utils.translator import Translator

router = APIRouter()
cloud_logger = CloudLogger()


class GetCompanyPeriodicExportSendableUserResponse(BaseSchema):
    user_id: str
    user_name: str
    disabled: bool


EXPORT_TYPES = ["normal", "custom"]
EXPORT_FREQUENCIES = ["daily", "weekly", "monthly"]


@router.get(
    "/sendable-users", response_model=List[GetCompanyPeriodicExportSendableUserResponse]
)
def get_sendable_users(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str,
    _company: Company = Depends(deps.is_company_user),
    _client_ip: str = Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.get_current_active_user),
    _admin_user: User = Depends(deps.is_user_admin),
):
    """自分自身を除いた企業所属のユーザーがCCに設定できるかどうかの情報を返却する

    ユーザー一覧は名前で昇順ソートしたものを返却する

    ・権限が「ダウンロード閲覧者」以上であれば送信可
    ・権限が「閲覧者」は送信不可
    """
    if company_id != current_user.company_id:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="アクセス対象外のデータへのアクセス",
        )
    try:
        users = crud.company.get_company_users(db=db, company_id=company_id)
        for i, user in enumerate(users):
            if user.uuid == current_user.uuid:
                del users[i]
                break

        response = [
            GetCompanyPeriodicExportSendableUserResponse(
                user_id=user.uuid,
                user_name=get_user_name(
                    user.last_name,
                    user.middle_name,
                    user.first_name,
                ),
                disabled=(
                    False if user.role_id >= RoleId.USER_DOWNLOADABLE_VIEWER else True
                ),
            )
            for user in users
        ]
        return sorted(response, key=lambda x: x.user_name)
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content="Internal Server Error",
        )


def get_next_export_date_from_weekday(
    now: datetime, check_time: datetime, target_weekday: int
) -> datetime:
    """曜日と時刻から次回エクスポート日時を計算する

    次回エクスポート日時は、
    ・指定の曜日が本日の場合、check_timeが現在時刻より未来なら当日、過去なら翌週とする
    ・指定の曜日が過去の場合、翌週の当該曜日とする
    ・指定の曜日が未来の場合、次回の曜日とする

    Args:
        now (datetime): 現在時刻(JST)。設定する時刻の基準がJSTのため
        check_time (datetime): 現在時刻(JST)の時刻をエクスポート時刻に変更した値
        target_weekday (int): エクスポートする曜日(月曜始まりの日曜終わりで、0-6)

    Return:
        次回エクスポート日時
    """
    MIN_WEEKDAY = 0
    MAX_WEEKDAY = 6
    now_weekday = now.weekday()

    if now_weekday == MAX_WEEKDAY:
        if now_weekday == target_weekday:
            if check_time < now:
                return check_time + timedelta(days=MAX_WEEKDAY + 1)
            else:
                return check_time
        else:
            return check_time + timedelta(days=target_weekday + 1)
    elif now_weekday == MIN_WEEKDAY:
        if now_weekday == target_weekday:
            if check_time < now:
                return check_time + timedelta(days=MAX_WEEKDAY + 1)
            else:
                return check_time
        else:
            return check_time + timedelta(days=now_weekday)
    elif now_weekday > MIN_WEEKDAY and now_weekday < MAX_WEEKDAY:
        if now_weekday == target_weekday:
            if check_time < now:
                return check_time + timedelta(days=MAX_WEEKDAY + 1)
            else:
                return check_time
        elif target_weekday < now_weekday:
            return check_time + timedelta(
                days=((MAX_WEEKDAY + 1) - (now_weekday - target_weekday))
            )
        else:
            return check_time + timedelta(days=target_weekday - now_weekday)
    else:
        raise ValueError("Invalid target_weekday")


def get_next_export_date(
    export_time: str,
    export_frequency: str,
    export_date_pattern: Optional[str],
    export_day_of_week: Optional[str],
):
    """定期エクスポート設定の情報から、次回エクスポート日時を計算する

    定期エクスポートの時刻はJST基準で設定されているため、現在時刻もJSTで計算する

    次回エクスポート日時は、
    ・頻度が毎日の場合、export_timeが現在時刻より未来なら当日、過去なら翌日とする
    ・頻度が毎週の場合、get_next_export_date_from_weekday関数で計算する
    ・頻度が毎月の場合、export_date_patternが現在日より過去なら翌月、現在日より未来なら当月とする

    Args:
        export_time (str): エクスポート時刻
        export_frequency (str): エクスポート頻度
        export_date_pattern (Optional[str]): エクスポート日。頻度が毎月の場合のみ利用
        export_day_of_week (Optional[str]): エクスポート曜日。頻度が毎週の場合のみ利用

    Return:
        次回エクスポート日時(JST時刻でタイムゾーン情報なし)
    """
    # export_timeのフォーマットチェック
    if not re.match(r"^\d{1,2}:\d{2}$", export_time):
        raise ValueError("Invalid export_time")

    now = datetime.now(timezone(timedelta(hours=+9), "JST"))
    next_export_time = None
    temp_export_time = datetime.strptime(
        f"{now.strftime('%Y-%m-%d')} {export_time}", "%Y-%m-%d %H:%M"
    )
    temp_export_time = temp_export_time.replace(tzinfo=ZoneInfo("Asia/Tokyo"))

    if export_frequency == "daily":
        # 時刻設定が現在の時刻より前なら翌日、後なら当日
        if temp_export_time < now:
            next_export_time = temp_export_time + timedelta(days=1)
        else:
            next_export_time = temp_export_time
    elif export_frequency == "weekly":
        if export_day_of_week is not None and export_day_of_week != "":
            target_weekday = None
            if export_day_of_week == "sunday":
                target_weekday = 6
            elif export_day_of_week == "monday":
                target_weekday = 0
            elif export_day_of_week == "tuesday":
                target_weekday = 1
            elif export_day_of_week == "wednesday":
                target_weekday = 2
            elif export_day_of_week == "thursday":
                target_weekday = 3
            elif export_day_of_week == "friday":
                target_weekday = 4
            elif export_day_of_week == "saturday":
                target_weekday = 5
            next_export_time = get_next_export_date_from_weekday(
                now, temp_export_time, target_weekday
            )
    elif export_frequency == "monthly":
        if export_date_pattern is not None and export_date_pattern != "":
            temp_date_time = None
            if export_date_pattern == "1":
                temp_date_time = temp_export_time.replace(day=1)
            elif export_date_pattern == "5":
                temp_date_time = temp_export_time.replace(day=5)
            elif export_date_pattern == "10":
                temp_date_time = temp_export_time.replace(day=10)
            elif export_date_pattern == "15":
                temp_date_time = temp_export_time.replace(day=15)
            elif export_date_pattern == "20":
                temp_date_time = temp_export_time.replace(day=20)
            elif export_date_pattern == "25":
                temp_date_time = temp_export_time.replace(day=25)
            elif export_date_pattern == "end":
                # TODO: 末日は必要になったら実装
                pass

            if temp_date_time is None:
                raise ValueError("Invalid temp_date_time")

            if temp_date_time < now:
                next_export_time = temp_date_time + relativedelta(months=1)
            else:
                next_export_time = temp_date_time

    # 値が作れなかったらエラーにする
    if next_export_time is None:
        raise ValueError("Invalid next_export_time")

    # タイムゾーン情報を削除して返却
    return next_export_time.replace(tzinfo=None)


@router.get("/settings", response_model=List[GetCompanyPeriodicExportSettingResponse])
def get_settings(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    _company: Company = Depends(deps.is_company_user),
    _client_ip: str = Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.get_current_active_user),
    _admin_user: User = Depends(deps.is_user_admin),
):
    """定期エクスポート設定の一覧情報を返却する

    次回エクスポート日時が設定されていないデータは無効な設定として返却する
    """
    if company_id != current_user.company_id:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="アクセス対象外のデータへのアクセス",
        )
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
                export_time=setting.export_time,
                export_frequency=setting.export_frequency,
                export_date_pattern=setting.export_date_pattern,
                export_day_of_week=setting.export_day_of_week,
                last_execute_at=setting.last_execute_at,
                next_execute_at=setting.next_execute_at,
                created_by=get_user_name(
                    setting.user.last_name,
                    setting.user.middle_name,
                    setting.user.first_name,
                ),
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


@router.post("/settings", response_model=str)
def create_setting(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    body: CreateCompanyPeriodicExportSettingBody,
    _company: Company = Depends(deps.is_company_user),
    _client_ip: str = Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.get_current_active_user),
    _admin_user: User = Depends(deps.is_user_admin),
):
    """定期エクスポート設定を新規作成する

    設定の作成上限に達していた場合は、エラーを返却する
    """
    if company_id != current_user.company_id:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="アクセス対象外のデータへのアクセス",
        )

    if len(body.name) == 0:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="名前が設定されていません",
        )
    if len(body.name) > 20:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="名前の文字数が20文字を超えています",
        )
    if body.description is not None and len(body.description) > 100:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="説明の文字数が100文字を超えています",
        )
    if body.export_type not in EXPORT_TYPES:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="不正なエクスポート種別です",
        )
    if body.export_frequency not in EXPORT_FREQUENCIES:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            conten="不正な頻度です",
        )
    if body.cc_user_ids is not None and len(body.cc_user_ids) > 10:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            conten="CCに追加する受信者の数が10件を超えています",
        )

    try:
        now = datetime.now()
        # 登録状態のチェック（有効な設定が10件を超えていたらエラーにする）
        settings = crud.company_periodic_export_setting.find_enabled_schedules(
            db=db,
            next_execute_at=now,
        )
        if len(settings) > 10:
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={"detail": "作成可能な定期エクスポート設定を超えています"},
            )

        export_character_code = (
            body.export_character_code if body.export_file_format != "Excel" else None
        )
        export_date_pattern = (
            body.export_date_pattern if body.export_frequency == "monthly" else None
        )
        export_day_of_week = (
            body.export_day_of_week if body.export_frequency == "weekly" else None
        )
        next_export_date = get_next_export_date(
            body.export_time,
            body.export_frequency,
            body.export_date_pattern,
            body.export_day_of_week,
        )

        setting_in = CompanyPeriodicExportSettingCreate(
            company_id=company_id,
            user_id=current_user.uuid,
            name=body.name,
            description=body.description,
            export_type=body.export_type,
            export_file_format=body.export_file_format,
            export_format=body.export_format,
            export_character_code=export_character_code,
            export_time=body.export_time,
            export_frequency=body.export_frequency,
            export_date_pattern=export_date_pattern,
            export_day_of_week=export_day_of_week,
            cc_user_ids=(
                " ".join(body.cc_user_ids)
                if body.cc_user_ids is not None and len(body.cc_user_ids) > 0
                else None
            ),
            next_execute_at=next_export_date,
        )
        crud.company_periodic_export_setting.create(db, obj_in=setting_in)
        db.commit()

        return "ok"

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get(
    "/settings/{setting_id}",
    response_model=GetCompanyPeriodicExportSettingDetailResponse,
)
def get_setting_detail(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str,
    setting_id: int,
    _company: Company = Depends(deps.is_company_user),
    _client_ip: str = Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.get_current_active_user),
    _admin_user: User = Depends(deps.is_user_admin),
):
    """定期エクスポート設定の詳細情報を取得する

    設定の編集を行う際に必要な情報を返却する
    """
    if company_id != current_user.company_id:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="アクセス対象外のデータへのアクセス",
        )

    try:
        setting = crud.company_periodic_export_setting.get_detail(
            db=db,
            id=setting_id,
            company_id=company_id,
        )
        cc_user_ids = []
        if setting.cc_user_ids is not None and len(setting.cc_user_ids) > 0:
            cc_user_ids = [
                user_id.strip()
                for user_id in setting.cc_user_ids.split(",")
                if not user_id.strip() == ""
            ]
        response = GetCompanyPeriodicExportSettingDetailResponse(
            id=setting.id,
            name=setting.name,
            description=setting.description,
            export_type=setting.export_type,
            export_file_format=setting.export_file_format,
            export_format=setting.export_format,
            export_character_code=setting.export_character_code,
            export_time=setting.export_time,
            export_frequency=setting.export_frequency,
            export_date_pattern=setting.export_date_pattern,
            export_day_of_week=setting.export_day_of_week,
            created_by=get_user_name(
                setting.user.last_name,
                setting.user.middle_name,
                setting.user.first_name,
            ),
            cc_user_ids=cc_user_ids,
        )
        return response
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content="Internal Server Error",
        )


@router.patch("/settings/{setting_id}", response_model=str)
def update_setting(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str,
    setting_id: int,
    body: UpdateCompanyPeriodicExportSettingBody,
    _company: Company = Depends(deps.is_company_user),
    _client_ip: str = Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.get_current_active_user),
    _admin_user: User = Depends(deps.is_user_admin),
):
    """指定の定期エクスポート設定を更新する"""
    if company_id != current_user.company_id:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="アクセス対象外のデータへのアクセス",
        )

    if len(body.name) == 0:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="名前が設定されていません",
        )
    if len(body.name) > 20:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="名前の文字数が20文字を超えています",
        )
    if body.description is not None and len(body.description) > 100:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="説明の文字数が100文字を超えています",
        )
    if body.export_type not in EXPORT_TYPES:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="不正なエクスポート種別です",
        )
    if body.export_frequency not in EXPORT_FREQUENCIES:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            conten="不正な頻度です",
        )
    if body.cc_user_ids is not None and len(body.cc_user_ids) > 10:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            conten="CCに追加する受信者の数が10件を超えています",
        )

    try:
        setting_obj = crud.company_periodic_export_setting.get_detail(
            db=db,
            id=setting_id,
            company_id=company_id,
        )

        export_character_code = (
            body.export_character_code if body.export_file_format != "Excel" else None
        )
        export_date_pattern = (
            body.export_date_pattern if body.export_frequency == "monthly" else None
        )
        export_day_of_week = (
            body.export_day_of_week if body.export_frequency == "weekly" else None
        )
        next_export_date = get_next_export_date(
            body.export_time,
            body.export_frequency,
            body.export_date_pattern,
            body.export_day_of_week,
        )

        setting_in = CompanyPeriodicExportSettingUpdate(
            name=body.name,
            description=body.description,
            export_type=body.export_type,
            export_file_format=body.export_file_format,
            export_format=body.export_format,
            export_character_code=export_character_code,
            export_time=body.export_time,
            export_frequency=body.export_frequency,
            export_date_pattern=export_date_pattern,
            export_day_of_week=export_day_of_week,
            cc_user_ids=(
                " ".join(body.cc_user_ids)
                if body.cc_user_ids is not None and len(body.cc_user_ids) > 0
                else None
            ),
            next_execute_at=next_export_date,
        )
        crud.company_periodic_export_setting.update(
            db, db_obj=setting_obj, obj_in=setting_in
        )
        db.commit()

        return "ok"

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.delete("/settings/{setting_id}")
def delete_setting(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str,
    setting_id: int,
    _company: Company = Depends(deps.is_company_user),
    _client_ip: str = Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.get_current_active_user),
    _admin_user: User = Depends(deps.is_user_admin),
):
    """指定の定期エクスポート設定を削除する"""
    if company_id != current_user.company_id:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="アクセス対象外のデータへのアクセス",
        )

    try:
        crud.company_periodic_export_setting.delete_by_company_id(
            db=db, id=setting_id, company_id=current_user.company_id
        )
        db.commit()
        return JSONResponse(
            status_code=200,
            content="Success",
        )
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            content={"detail": "削除処理でエラーが発生しました"},  # TODO
            status_code=500,
        )


@router.patch("/execute")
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

        settings = crud.company_periodic_export_setting.find_ready_schedules(
            db=db,
            next_execute_at=now,
        )
        if len(settings) == 0:
            return JSONResponse(
                status_code=200,
                content="No target data",
            )

        for setting in settings:
            periodic_export(db=db, background_tasks=background_tasks, setting=setting)
            db.commit()

        return JSONResponse(content=jsonable_encoder({"result count": len(settings)}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            content={"detail": "定期エスクスポート失敗"}, status_code=400
        )


def periodic_export(
    db: Session,
    background_tasks: BackgroundTasks,
    setting: CompanyPeriodicExportSetting,
):
    """定期エクスポート処理を行う

    定期エクスポート設定の状態が以下の場合、設定を無効にする
    ・定期エクスポート設定に紐づく企業とユーザーが削除されている
    ・定期エクスポート設定を作成したユーザーの権限が管理者でない
    ・定期エクスポート設定の「CCで選択したユーザー」に権限が「ダウンロード閲覧者」未満のものがある

    エクスポート処理が正常に呼び出せた場合、ログを保存する
    """
    company_id = setting.company_id

    # userやcompanyがない、またはユーザーに管理者権限がなければ無効にする
    if (
        setting.company is None
        or setting.user is None
        or setting.user.role_id not in RoleId.get_user_admin()
    ):
        crud.company_periodic_export_setting.disable(
            db=db, id=setting.id, company_id=company_id
        )
        return

    # CCユーザーに権限がなければ無効にする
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
            return
        is_invalid_cc_user = False
        for cc_user in cc_users:
            if cc_user.role_id < RoleId.USER_DOWNLOADABLE_VIEWER:
                is_invalid_cc_user = True
                break
        if is_invalid_cc_user:
            crud.company_periodic_export_setting.disable(
                db=db, id=setting.id, company_id=company_id
            )
            return

    # エクスポート処理の呼び出し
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
        setting.company.name,
        PlanId(setting.company.plan_id).to_string(),
        setting.user,
        sds_uuid_list,
        setting.export_type,
        setting.export_file_format,
        setting.export_format,
        setting.export_character_code,
        cc_emails=[user.email for user in cc_users],
    )

    error_message = None
    if response.status_code != 200:
        error_message = response.body

    next_export_date = get_next_export_date(
        setting.export_time,
        setting.export_frequency,
        setting.export_date_pattern,
        setting.export_day_of_week,
    )
    setting_in = UpdateNextExecuteAtCompanyPeriodicExportSetting(
        next_execute_at=next_export_date,
    )
    crud.company_periodic_export_setting.update(db, db_obj=setting, obj_in=setting_in)

    log_in = CompanyPeriodicExportLogCreate(
        company_periodic_export_setting_id=setting.id,
        company_id=company_id,
        execute_at=datetime.now(),
        error=error_message,
    )
    crud.company_periodic_export_log.create(db, obj_in=log_in)


def get_user_name(last_name: str, middle_name: str, first_name: str):
    """ユーザー名の組み立てて返却する"""
    return " ".join(
        [
            name
            for name in [
                last_name,
                middle_name,
                first_name,
            ]
            if len(name) != 0
        ]
    )
