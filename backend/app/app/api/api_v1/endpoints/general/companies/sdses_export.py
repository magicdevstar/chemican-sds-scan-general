import requests
from typing import Any, List, Optional
from fastapi import APIRouter, BackgroundTasks, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from typing_extensions import TypedDict
from app import crud
from app.api import deps
from app.constant.enum import PlanId, StatusId
from app.core.config import settings
from app.models.company import Company
from app.models.sds import Sds
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.company import ExportCompanySdsesBody
from app.utils.translator import Translator


router = APIRouter()
cloud_logger = CloudLogger()


class ExportOperation(TypedDict):
    name: str
    formats: Optional[List[str]]
    selectable_character_code: bool


class GetCompanyExportOperations(TypedDict):
    normal: list[ExportOperation]
    custom: Optional[list[ExportOperation]]


NORMAL_OPERATIONS = [
    {"name": "Excel", "selectable_character_code": False},
    {
        "name": "標準CSV",
        "formats": ["SDS単位", "製品単位", "化学物質単位"],
        "selectable_character_code": True,
    },
    {
        "name": "標準CREATE SIMPLE 製品DB CSV",
        "selectable_character_code": True,
    },
]


# TODO: 現状この処理で発生したエラーはユーザに通知されず、ユーザ側は成功したように見えるため、対応が必要
def request_sds_export_api(
    url: str,
    sds_uuid_list: Optional[List[str]],
    user_id: str,
    company_id: str,
    cc_emails: Optional[List[str]],
):
    logger = CloudLogger()
    logger.log(
        "info",
        f"request_sds_export_api: {url}, sds_uuid_list: {sds_uuid_list} user_id: {user_id} company_id: {company_id} cc_emails: {cc_emails}",
    )
    try:
        requests.post(
            url,
            headers={"Content-Type": "application/json"},
            json={
                "sds_uuid_list": sds_uuid_list,
                "user_id": user_id,
                "company_id": company_id,
                "cc_emails": cc_emails,
            },
        )
    except Exception as e:
        logger.log("error", f"Excel export request failed: {e}")


# TODO: 現状この処理で発生したエラーはユーザに通知されず、ユーザ側は成功したように見えるため、対応が必要
def request_create_simple_api(
    url: str,
    user_first_name: str,
    user_last_name: str,
    user_email: str,
    company_id: str,
    company_name: str,
    company_plan: str,
    sds_uuid_list: List[str],
    export_format: Optional[str],
    custom_format_key: Optional[str],
    character_code: str,
    cc_emails: Optional[List[str]],
):
    """SDS_EXPORT_CREATE_SIMPLE_APIへのエクスポート要求を行う

    カスタムエクスポートを実行する場合は、custom_format_keyにエクスポート処理を特定させるキーを設定すること。

    Args:
        url (str): エンドポイントのフルパス
        user_first_name (str): リクエストユーザーの名字
        user_last_name (str): リクエストユーザーの名前
        user_email (str): リクエストユーザーのEmail。エクスポート完了後のメール送信先
        company_id (str): 企業のUUID
        company_name (str): 企業名
        company_plan (str): 企業の契約プラン
        sds_uuid_list (List[str]): エクスポート対象SDSのUUID一覧
        export_format (Optional[str]): エクスポート種別
        custom_format_key (Optional[str]): カスタムエクスポートの判定キー
        character_code (str): エクスポート文字コード
        cc_emails (Optional[List[str]]): エクスポート結果を送信するCCのアドレス
    """
    logger = CloudLogger()
    logger.log(
        "info",
        f"request_create_simple_api: {url}, user_first_name: {user_first_name}, user_last_name: {user_last_name}, user_email: {user_email}, company_id: {company_id}, company_name: {company_name}, company_plan: {company_plan}, sds_uuid_list: {sds_uuid_list}, export_format: {export_format}, custom_format_key: {custom_format_key}, character_code: {character_code}, cc_emails: {cc_emails}",
    )
    try:
        requests.post(
            url,
            headers={"Content-Type": "application/json"},
            json={
                "userFirstName": user_first_name,
                "userLastName": user_last_name,
                "userEmail": user_email,
                "companyId": company_id,
                "companyName": company_name,
                "companyPlan": company_plan,
                "sdsIds": sds_uuid_list,
                "exportFormat": export_format,
                "customFormatKey": custom_format_key,
                "characterCode": character_code,
                "ccEmails": cc_emails,
            },
        )
    except Exception as e:
        logger.log("error", f"CSV export request failed: {e}")


def export_sds(
    background_tasks: BackgroundTasks,
    db: Session,
    company_id: str,
    company_name: str,
    company_plan: str,
    export_user_id: str,
    export_user_first_name: str,
    export_user_last_name: str,
    export_user_email: str,
    sds_uuid_list: list[str],
    export_type: str,
    export_file_format: str,
    export_format: Optional[str],
    character_code: Optional[str],
    cc_emails: Optional[List[str]],
) -> Optional[str]:
    """SDSエクスポート処理を呼び出す

    Args:
        company_id (str): 企業のUUID
        company_name (str): 企業名
        company_plan (str): 企業の契約プラン
        sds_uuid_list (List[str]): エクスポート対象SDSのUUID一覧
        export_format (Optional[str]): エクスポート種別
        custom_format_key (Optional[str]): カスタムエクスポートの判定キー
        character_code (Optional[str]): エクスポート文字コード
        cc_emails (Optional[List[str]]): エクスポート結果を送信するCCのアドレス

    Returns:
        Optional[str]: 何らかのエラーが発生した場合、エラーメッセージを返す
    """
    try:
        if export_type == "normal":
            if export_file_format == "Excel":
                background_tasks.add_task(
                    request_sds_export_api,
                    f"{settings.SDS_GOLANG_API}/companies/{company_id}/users/{export_user_id}/export",
                    sds_uuid_list,
                    export_user_id,
                    company_id,
                    cc_emails,
                )
            else:
                if export_file_format == "標準CSV":
                    endpoint = "normal/csv"
                elif export_file_format == "標準CREATE SIMPLE 製品DB CSV":
                    endpoint = "normal/create-simple"
                background_tasks.add_task(
                    request_create_simple_api,
                    f"{settings.SDS_EXPORT_CREATE_SIMPLE_API}/api/export/{endpoint}",
                    export_user_first_name,
                    export_user_last_name,
                    export_user_email,
                    company_id,
                    company_name,
                    company_plan,
                    sds_uuid_list,
                    export_format,
                    None,
                    character_code,
                    cc_emails,
                )
        elif export_type == "custom":
            export_query = crud.company_custom_export_format.get_by_export_format(
                db=db,
                company_id=company_id,
                export_format=export_format,
            )
            if export_file_format == "カスタムCSV":
                endpoint = "custom/csv"
            elif export_file_format == "カスタムCREATE SIMPLE":
                endpoint = "custom/create-simple"
            background_tasks.add_task(
                request_create_simple_api,
                f"{settings.SDS_EXPORT_CREATE_SIMPLE_API}/api/export/{endpoint}",
                export_user_first_name,
                export_user_last_name,
                export_user_email,
                company_id,
                company_name,
                company_plan,
                sds_uuid_list,
                export_format,
                export_query.custom_format_key,
                character_code,
                cc_emails,
            )
    except Exception as e:
        return f"Export failed: {e}"


def export_sdses_task(
    background_tasks: BackgroundTasks,
    db: Session,
    sds_uuid_list: Optional[List[str]],
    company_id: str,
    company_name: str,
    company_plan: str,
    current_user_id: str,
    current_user_first_name: str,
    current_user_last_name: str,
    current_user_email: str,
    body: ExportCompanySdsesBody,
):
    """エクスポート対象のSDSを検索し、SDSエクスポート処理を呼び出す
    ただし、sds_uuid_listが指定されている場合は、検索を行わない。
    この関数はバックグラウンドタスクとして実行され、エクスポート処理を非同期で行う。

    Args:
        background_tasks (BackgroundTasks): バックグラウンドタスク
        db (Session): DBセッション
        sds_uuid_list (Optional[List[str]]): エクスポート対象SDSのUUID一覧
        company_id (str): 企業のUUID
        company (Company): 企業情報
        current_user (User): 現在のユーザー情報
        body (ExportCompanySdsesBody): エクスポート設定の指定と絞り込み条件
    """
    logger = CloudLogger()
    try:
        if sds_uuid_list is None or len(sds_uuid_list) == 0:
            sds_ids = crud.sds.get_sds_ids_for_export(
                db,
                company_id=company_id,
                keyword_list=body.keyword_list,
                status_id_list=body.status_id_list,
                manufacturer_name=body.manufacturer_name,
                sds_name=body.sds_name,
                product_name=body.product_name,
                product_code=body.product_code,
                revised_at_start_date=body.revised_at_start_date,
                revised_at_end_date=body.revised_at_end_date,
                created_at_start_date=body.created_at_start_date,
                created_at_end_date=body.created_at_end_date,
                user_id_list=body.user_id_list,
                department_id_list=body.department_id_list,
                tag_id_list=body.tag_id_list,
                dynamic_list_id_list=body.dynamic_list_id_list,
                is_order_by_desc=True,
                is_latest_only=body.is_latest_only,
            )
            sds_uuid_list = [sds_id for sds_id in sds_ids]

        return export_sds(
            background_tasks,
            db,
            company_id,
            company_name,
            company_plan,
            current_user_id,
            current_user_first_name,
            current_user_last_name,
            current_user_email,
            sds_uuid_list,
            body.export_type,
            body.file_format,
            body.export_format,
            body.character_code,
            None,
        )
    except Exception as e:
        db.rollback()
        logger.log("error", f"SDS export failed! company_id: {company_id}\n{e}")


def check_export_sdses_params(body: ExportCompanySdsesBody) -> Optional[Any]:
    """export_sdsesのBodyパラメータをチェックする

    Args:
        body (ExportCompanySdsesBody): エクスポート設定の指定と絞り込み条件
    Returns:
        Optional[str]: エクスポートに失敗した場合のみエラーメッセージ(content)を返す
    """
    if (
        body.status_id_list is not None
        and StatusId.SECOND_CHECK_DONE not in body.status_id_list
    ):
        return {
            "detail": Translator.t("messages.analysis_complete_not_included_error"),
        }

    if body.export_type == "normal":
        if body.file_format == "標準CSV":
            if body.export_format is None:
                return "Export format is required for normal csv export"
            if body.character_code is None:
                return "Character code is required for normal csv export"
        elif body.file_format == "標準CREATE SIMPLE 製品DB CSV":
            if body.character_code is None:
                return "Character code is required for normal create simple export"
        elif body.file_format != "Excel":
            return Translator.t("messages.invalid_file_format")
    elif body.export_type == "custom":
        if body.file_format == "カスタムCSV":
            if body.export_format is None:
                return "Export format is required for custom csv export"
            if body.character_code is None:
                return "Character code is required for custom csv export"
        elif body.file_format == "カスタムCREATE SIMPLE":
            if body.character_code is None:
                return "Character code is required for custom create simple export"
        else:
            return Translator.t("messages.invalid_file_format")
    else:
        return Translator.t("messages.invalid_export_type")

    return None


@router.post("", response_model=str)
async def export_sdses(
    *,
    background_tasks: BackgroundTasks,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    body: ExportCompanySdsesBody,
    company: Company = Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    _client_ip=Depends(deps.is_whitelist_ip),
    _has_permission=Depends(deps.has_sds_export_permission),
):
    """SDSのエクスポート依頼を受け付け、エクスポートAPIに処理を移譲する

    ファイル形式がExcelの場合はSDS Export APIに、それ以外はCREATE SIMPLE APIにリクエストする。
    エクスポートできないSDSのIDやステータスが指定されていた場合、エラーにする

    Args:
        company_id (str): エクスポートを実行する企業のUUID
        body (ExportCompanySdsesBody): エクスポート設定の指定と絞り込み条件
    """
    if current_user.company_id != company_id:
        return JSONResponse(
            status_code=400,
            content=Translator.t("messages.bad_request"),
        )
    error_content = check_export_sdses_params(body)
    if error_content is not None:
        return JSONResponse(
            status_code=400,
            content=error_content,
        )
    cloud_logger.log("info", f"Export SDS Body: {body}")
    try:
        to_export_sds_uuid_list = []
        # Export selected SDS list
        if body.sds_uuid_list is not None and len(body.sds_uuid_list) > 0:
            query = (
                db.query(Sds.uuid, Sds.name, Sds.status_id)
                .filter(Sds.deleted_at.is_(None))
                .filter(Sds.uuid.in_(body.sds_uuid_list))
                .order_by(Sds.created_at.desc(), Sds.id.asc())
            )
            sdses = crud.sds.get_sdses_by_uuid(
                db=db,
                uuid_list=body.sds_uuid_list,
                query=query,
            )

            # 分析完了のみエクスポート可
            denied_sds_list = []
            for sds in sdses:
                if sds.status_id not in {
                    StatusId.SECOND_CHECK_DONE,
                }:
                    denied_sds_list.append({"uuid": sds.uuid, "name": sds.name})
            if denied_sds_list:
                return JSONResponse(
                    content={
                        "detail": Translator.t(
                            "messages.incomplete_analysis_export_error"
                        ),
                        "denied_sds_list": denied_sds_list,
                    },
                    status_code=400,
                )
            to_export_sds_uuid_list = [to_export_sds.uuid for to_export_sds in sdses]

        background_tasks.add_task(
            export_sdses_task,
            background_tasks,
            db,
            to_export_sds_uuid_list,
            company_id,
            company.name,
            PlanId(company.plan_id).to_string(),
            current_user.uuid,
            current_user.first_name,
            current_user.last_name,
            current_user.email,
            body,
        )
        return JSONResponse(status_code=200, content="Success")

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t("messages.bad_request"),
        )


@router.get("/operations", response_model=GetCompanyExportOperations)
def get_company_export_operations(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    _company=Depends(deps.is_company_user),
    _client_ip=Depends(deps.is_whitelist_ip),
    _has_permission=Depends(deps.has_sds_read_permission),
) -> Any:
    """エクスポートモーダルで実行できる操作情報を返却する

    データ形式カスタマイズの契約をしている企業の場合、エクスポート種別「カスタム」の情報も返却する

    Args:
        company_id (str): 企業のUUID

    Returns:
        GetCompanyExportOperations: 対象企業が実行できるSDSエクスポートの操作情報

    Note:
        エクスポート可能な文字コードについてはShiftJISとUTF8から増える予定がないため、返却していない
    """
    try:
        # カスタム契約の有無で情報取得する処理を入れる
        queries = crud.company_custom_export_format.find_custom_queries(
            db=db, company_id=company_id
        )
        custom_csv = None
        custom_simple = None
        if queries is not None and len(queries) > 0:
            custom_csv = ExportOperation(
                name="カスタムCSV",
                formats=[
                    query.export_format
                    for query in queries
                    if query.file_format == "カスタムCSV"
                ],
                selectable_character_code=True,
            )

        if custom_csv is None and custom_simple is None:
            res = jsonable_encoder(
                {
                    "normal": NORMAL_OPERATIONS,
                }
            )
            return JSONResponse(content=res)
        else:
            operations = [
                data for data in [custom_csv, custom_simple] if data is not None
            ]
            res = jsonable_encoder(
                {
                    "normal": NORMAL_OPERATIONS,
                    "custom": operations,
                }
            )
            return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
