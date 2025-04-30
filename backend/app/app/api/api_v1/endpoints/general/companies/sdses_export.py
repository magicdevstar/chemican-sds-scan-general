import requests
from typing import Any, List, Optional
from fastapi import APIRouter, BackgroundTasks, Depends, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from typing_extensions import TypedDict
from app import crud
from app.api import deps
from app.constant.enum import PlanId, StatusId
from app.core.config import settings
from app.models.company import Company
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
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
        print(f"Excel export request failed: {e}")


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
        print(f"CSV export request failed: {e}")


def export_sds(
    background_tasks: BackgroundTasks,
    db: Session,
    company_id: str,
    company_name: str,
    company_plan: str,
    export_user: User,
    sds_uuid_list: list[str],
    export_type: str,
    export_file_format: str,
    export_format: Optional[str],
    character_code: Optional[str],
    cc_emails: Optional[List[str]],
) -> JSONResponse:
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
    """
    if export_type == "normal":
        # Excelエクスポート
        if export_file_format == "Excel":
            background_tasks.add_task(
                request_sds_export_api,
                f"{settings.SDS_GOLANG_API}/companies/{company_id}/users/{export_user.uuid}/export",
                sds_uuid_list,
                export_user.uuid,
                company_id,
                cc_emails,
            )
        # 通常CSVエクスポート
        elif export_file_format == "標準CSV":
            if export_format is None:
                return JSONResponse(
                    status_code=400,
                    content="Export format is required for normal csv export",
                )
            if character_code is None:
                return JSONResponse(
                    status_code=400,
                    content="Character code is required for normal csv export",
                )
            background_tasks.add_task(
                request_create_simple_api,
                f"{settings.SDS_EXPORT_CREATE_SIMPLE_API}/api/export/normal/csv",
                export_user.first_name,
                export_user.last_name,
                export_user.email,
                company_id,
                company_name,
                company_plan,
                sds_uuid_list,
                export_format,
                None,
                character_code,
                cc_emails,
            )
        # 標準CREATE SIMPLEエクスポート
        elif export_file_format == "標準CREATE SIMPLE 製品DB CSV":
            if character_code is None:
                return JSONResponse(
                    status_code=400,
                    content="Character code is required for normal create simple export",
                )
            background_tasks.add_task(
                request_create_simple_api,
                f"{settings.SDS_EXPORT_CREATE_SIMPLE_API}/api/export/normal/create-simple",
                export_user.first_name,
                export_user.last_name,
                export_user.email,
                company_id,
                company_name,
                company_plan,
                sds_uuid_list,
                None,
                None,
                character_code,
                cc_emails,
            )
        else:
            return JSONResponse(
                status_code=400,
                content=Translator.t("messages.export_format_required"),
            )
    elif export_type == "custom":
        export_query = crud.company_custom_export_format.get_by_export_format(
            db=db,
            company_id=company_id,
            export_format=export_format,
        )

        # カスタムCSVエクスポート
        if export_file_format == "カスタムCSV":
            if export_format is None:
                return JSONResponse(
                    status_code=400,
                    content="Export format is required for custom csv export",
                )
            if character_code is None:
                return JSONResponse(
                    status_code=400,
                    content="Character code is required for custom csv export",
                )
            background_tasks.add_task(
                request_create_simple_api,
                f"{settings.SDS_EXPORT_CREATE_SIMPLE_API}/api/export/custom/csv",
                export_user.first_name,
                export_user.last_name,
                export_user.email,
                company_id,
                company_name,
                company_plan,
                sds_uuid_list,
                export_format,
                export_query.custom_format_key,
                character_code,
                cc_emails,
            )
        # カスタムCREATE SIMPLEエクスポート
        elif export_file_format == "カスタムCREATE SIMPLE":
            if character_code is None:
                return JSONResponse(
                    status_code=400,
                    content="Character code is required for custom create simple export",
                )
            background_tasks.add_task(
                request_create_simple_api,
                f"{settings.SDS_EXPORT_CREATE_SIMPLE_API}/api/export/custom/create-simple",
                export_user.first_name,
                export_user.last_name,
                export_user.email,
                company_id,
                company_name,
                company_plan,
                sds_uuid_list,
                export_format,
                export_query.custom_format_key,
                character_code,
                cc_emails,
            )
        else:
            return JSONResponse(
                status_code=400,
                content=Translator.t("messages.export_format_required"),
            )
    else:
        return JSONResponse(
            status_code=400,
            content=Translator.t("messages.invalid_export_type"),
        )

    return JSONResponse(status_code=200, content="Success")


@router.get("")
async def get_sds_export(
    *,
    background_tasks: BackgroundTasks,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    keyword: Optional[list[str]] = Query(default=[StatusId.SECOND_CHECK_DONE]),
    status_id_list: Optional[List[int]] = Query(default=[StatusId.SECOND_CHECK_DONE]),
    company: Company = Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_sds_export_permission),
    sds_uuid_list: Optional[List[str]] = Query(default=None),
    export_type: str = Query(default=None),
    file_format: str = Query(default=None),
    export_format: Optional[str] = Query(default=None),
    character_code: Optional[str] = Query(default=None),
    # filter
    is_whole_sdses: bool = Query(default=False),
    is_selected_whole_sdses: bool = Query(default=False),
    keyword_list: List[str] = Query(default=[]),
    order_by_created_at: str = Query(default=""),
    order_by_revised_at: str = Query(default=""),
    order_by_name: str = Query(default=""),
    order_by_status: str = Query(default=""),
    order_by_assessed_at: str = Query(default=""),
    order_by_supplier_confirmed_at: str = Query(default=""),
    user_id_list: List[str] = Query(default=[]),
    tag_id_list: List[int] = Query(default=[]),
    department_id_list: List[str] = Query(default=[]),
    dynamic_list_id_list: List[int] = Query(default=[]),
    sds_name: str = Query(default=""),
    product_name: str = Query(default=""),
    revised_at_start_date: str = Query(default=""),
    revised_at_end_date: str = Query(default=""),
    created_at_start_date: str = Query(default=""),
    created_at_end_date: str = Query(default=""),
    has_product: bool = Query(default=False),
    has_section1: bool = Query(default=False),
    has_section2: bool = Query(default=False),
    has_section3: bool = Query(default=False),
    has_section8: bool = Query(default=False),
    has_section8_acgih: bool = Query(default=False),
    has_section8_jsoh: bool = Query(default=False),
    has_section8_dnel_dmel: bool = Query(default=False),
    has_section9: bool = Query(default=False),
    has_section14: bool = Query(default=False),
    has_section15: bool = Query(default=False),
    has_assistant_log_cannot_analysis: bool = Query(default=False),
    has_assistant_log_reconfirmation: bool = Query(default=False),
    is_latest_only: bool = Query(default=False),
) -> Any:
    """SDSのエクスポート依頼を受け付け、エクスポートAPIに処理を移譲する

    ファイル形式がExcelの場合はSDS Export APIに、それ以外はCREATE SIMPLE APIにリクエストする

    Args:
        company_id (str): エクスポートを実行する企業のUUID
        export_type (str): エクスポート種別。「normal」か「custom」
        file_format (str): ファイル形式
        export_format (str): エクスポート形式
        character_code (str): エクスポート文字コード。「shift-jis」か「utf-8」
        sds_uuid_list (list[str]): エクスポート対象SDSのUUID一覧
    """
    try:
        to_export_sds_uuid_list = []
        # Export selected SDS list
        if sds_uuid_list and not is_selected_whole_sdses:
            sdses = crud.sds.get_sdses_by_uuid(
                db=db,
                uuid_list=sds_uuid_list,
            )
        elif is_whole_sdses:
            status_id_list = [StatusId.SECOND_CHECK_DONE]
            sdses = crud.sds.get_sdses(
                db,
                company_id=company_id,
                status_id_list=status_id_list,
                is_order_by_desc=True,
                limit=None,
            )
        # Export All SDS with filter
        else:
            if status_id_list is None or len(status_id_list) == 0:
                status_id_list = StatusId.to_list()
            sdses = crud.sds.get_sdses(
                db,
                company_id=company_id,
                status_id_list=status_id_list,
                user_id_list=user_id_list,
                department_id_list=department_id_list,
                tag_id_list=tag_id_list,
                dynamic_list_id_list=dynamic_list_id_list,
                order_by_created_at=order_by_created_at,
                order_by_revised_at=order_by_revised_at,
                order_by_assessed_at=order_by_assessed_at,
                order_by_name=order_by_name,
                order_by_status=order_by_status,
                order_by_supplier_confirmed_at=order_by_supplier_confirmed_at,
                keyword_list=keyword_list,
                sds_name=sds_name,
                product_name=product_name,
                revised_at_start_date=revised_at_start_date,
                revised_at_end_date=revised_at_end_date,
                created_at_start_date=created_at_start_date,
                created_at_end_date=created_at_end_date,
                has_product=has_product,
                has_section1=has_section1,
                has_section2=has_section2,
                has_section3=has_section3,
                has_section8=has_section8,
                has_section8_acgih=has_section8_acgih,
                has_section8_jsoh=has_section8_jsoh,
                has_section8_dnel_dmel=has_section8_dnel_dmel,
                has_section9=has_section9,
                has_section14=has_section14,
                has_section15=has_section15,
                has_assistant_log_cannot_analysis=has_assistant_log_cannot_analysis,  # noqa E501
                has_assistant_log_reconfirmation=has_assistant_log_reconfirmation,  # noqa E501
                is_latest_only=is_latest_only,
                is_order_by_desc=True,
                limit=None,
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
                    "detail": Translator.t("messages.incomplete_analysis_export_error"),
                    "denied_sds_list": denied_sds_list,
                },
                status_code=400,
            )
        to_export_sds_uuid_list = [to_export_sds.uuid for to_export_sds in sdses]

        if status_id_list is None:
            status_id_list = [StatusId.SECOND_CHECK_DONE]
        if current_user.company_id != company_id:
            return JSONResponse(
                status_code=400,
                content=Translator.t("messages.bad_request"),
            )

        return export_sds(
            background_tasks,
            db,
            company_id,
            company.name,
            PlanId(company.plan_id).to_string(),
            current_user,
            to_export_sds_uuid_list,
            export_type,
            file_format,
            export_format,
            character_code,
            None,
        )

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
