import csv
import os
import re
from datetime import datetime, timedelta
from typing import Any, List, Optional

from app import crud
from app.api import deps
from app.core.config import settings
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.plugin.hubspot import api_search_contact_by_email
from app.plugin.slack import sendError, sendSlackNotification
from app.schemas import DynamicListCreate
from app.schemas.base import BaseSchema
from app.schemas.sds import CreatedUser
from app.utils.sanatizer import escape_html
from fastapi import APIRouter, Depends, status
from pydantic import BaseModel, Field, field_validator
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app.utils.translator import Translator
from app.plugin.asana import create_checklist_request_task

router = APIRouter()
cloud_logger = CloudLogger()
BIGQUERY_DATASET = os.getenv("BIGQUERY_DATASET")

class ReadDynamicListsItem(BaseSchema):
    id: int
    name: str
    description: Optional[str] = None
    created_user: Optional[CreatedUser] = None
    total: int
    new_sds_count: int
    is_new: bool
    is_query_ready: bool
    updated_at: Optional[datetime] = None
    suspended_at: Optional[datetime] = None
    last_count: int = 0
    created_at: Optional[datetime] = None
    version_updated_at: Optional[datetime] = None


class ReadDynamicLists(BaseSchema):
    total: int
    items: list[ReadDynamicListsItem]

class VersionDetail(BaseModel):
    version_name: str
    update_content: Optional[str] = None
    updated_company_name: Optional[str] = None
    updated_user_name: Optional[str] = None
    updated_at: Optional[datetime] = None

class ReadDynamicList(BaseSchema):
    id: int
    name: str
    description: Optional[str] = None
    created_by: str
    total: int
    updated_at: Optional[datetime] = None
    last_count: int = 0
    version_details: Optional[List[VersionDetail]] = []  # バージョン情報のリストを追加

class CreateDynamicListResponse(BaseSchema):
    id: int
    name: str
    description: str
    created_by: str
    updated_at: Optional[datetime] = None


class RequestDynamicListResponse(BaseSchema):
    id: int
    name: str
    description: str
    created_by: str
    updated_at: Optional[datetime] = None


@router.get("", response_model=ReadDynamicLists)
def read_dynamic_lists(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = 50,
    page: Optional[int] = 0,
    show_all: Optional[bool] = True,
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
) -> Any:
    try:
        skip = page * limit

        dynamic_lists = crud.dynamic_list.get_multi_by_company_id(
            db=db,
            company_id=current_user.company_id,
            limit=limit,
            skip=skip,
            show_all=show_all
        )

        for dl in dynamic_lists:
            last_updated_at = crud.dynamic_list_result.get_latest_update_by_list_id(
                db=db, dynamic_list_id=dl.id, company_id=current_user.company_id)

             # dynamic_list_versionから最新のupdated_atを取得
            latest_version = crud.dynamic_list_version.get_latest_update_by_dynamic_list_id(
                db=db, dynamic_list_id=dl.id)

            # updated_at を設定
            if last_updated_at:
                dl.updated_at = last_updated_at

            if latest_version:
                dl.version_updated_at = latest_version.updated_at

        total = crud.dynamic_list.count(
            db=db, company_id=current_user.company_id)

        return ReadDynamicLists(total=total, items=dynamic_lists)

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


def replace_special_characters(value):
    # 特殊記号のパターン（英数字とスペース以外の全ての文字）
    special_characters_pattern = re.compile(r"[^\w\s]", re.UNICODE)
    return special_characters_pattern.sub(" ", value)


class CreateDynamicListBody(BaseModel):
    law_regulation_ids: List[str] = Field(default=[])
    extraction_targets: List[str] = Field(default=[])
    title: str = Field(default="", min_length=1)
    description: str = Field(default="", min_length=1)

    @field_validator("title")
    def validate_title(cls, value):
        return escape_html(value)

    @field_validator("description")
    def validate_description(cls, value):
        return escape_html(value)


@router.post("", response_model=CreateDynamicListResponse)
def create_dynamic_list(
    *,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
    body: CreateDynamicListBody,
    is_active_create_checklist_feature=Depends(deps.is_active_create_checklist_feature),
) -> Any:
    try:
        if not is_active_create_checklist_feature:
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content="403 Forbidden",
            )
        law_id_set = set()
        regulation_id_set = set()
        law_regulation_map = {}
        for law_regulation_id in body.law_regulation_ids:
            law_id, regulation_id = law_regulation_id.split("-")
            law_id_set.add(law_id)
            if not regulation_id == "all":
                regulation_id_set.add(regulation_id)

            if law_id not in law_regulation_map:
                law_regulation_map[law_id] = set()
            law_regulation_map[law_id].add(regulation_id)

        use_sds3_cas = "section3Cas" in body.extraction_targets
        use_sds3_material = "section3Material" in body.extraction_targets
        use_sds15 = "section15" in body.extraction_targets

        cas_numbers = set()
        material_names = set()

        targets = []
        if use_sds3_cas:
            targets.append("cas")
        if use_sds3_material:
            targets.append("name")

        for law_id in law_regulation_map.keys():
            regulation_id_set = law_regulation_map[law_id]
            for regulation_id in regulation_id_set:
                for t in targets:
                    try:
                        file_path = f"./check_list_csv/{regulation_id}_{t}.csv" if regulation_id != "all" else f"./check_list_csv/{law_id}_{t}.csv"
                        with open(file_path) as f:
                            reader = csv.reader(f)
                            for row in reader:
                                if t == "cas":
                                    cas_numbers.add(f"'{row[0]}'")
                                elif t == "name":
                                    material_name = replace_special_characters(row[0])
                                    material_names.add(f"'{material_name}'")
                    except FileNotFoundError as e:
                        continue

        regulation_conditions = []
        for law_id, regulation_ids in law_regulation_map.items():
            if "all" in regulation_ids:
                regulation_conditions.append(f"law_id = {law_id}")
            else:
                for regulation_id in regulation_ids:
                    regulation_conditions.append(f"(law_id = {law_id} AND regulation1_id = {regulation_id})")

        regulation_condition_query = " OR ".join(regulation_conditions)

        query_regulation = f"""
        RegulationMatches AS (
            SELECT
                sds_id
            FROM
                {BIGQUERY_DATASET}.public_sds_section15
            WHERE
                ({regulation_condition_query})
                AND applicable = True
                AND deleted_at is NULL
            GROUP BY
                sds_id
        )
        """
        query_cas = f"""
        CasMatches AS (
            SELECT
                public_sds.uuid AS sds_id,
                STRING_AGG (DISTINCT public_sds_section3_cas.cas_number, ', ') AS cas_numbers
            FROM
                {BIGQUERY_DATASET}.public_sds
                LEFT JOIN {BIGQUERY_DATASET}.public_sds_section3_cas ON public_sds.uuid = public_sds_section3_cas.sds_id
            WHERE
                public_sds_section3_cas.cas_number IN ({ ",".join(cas_numbers) })
                AND public_sds_section3_cas.deleted_at IS NULL
            GROUP BY
                public_sds.uuid
        )
        """
        query_material = f"""
        MaterialMatches AS (
            SELECT
                sds_id,
                STRING_AGG (material_name, ', ') AS material_names
            FROM
                {BIGQUERY_DATASET}.public_sds_section3_material
            WHERE
                material_name IN ({ ", ".join(material_names) })
                AND deleted_at IS NULL
            GROUP BY
                sds_id
        )
        """
        with_query = []
        concat_if_query = []
        conditions = []

        if use_sds15:
            with_query.append(query_regulation)
            concat_if_query.append("IF (reg.sds_id IS NOT NULL, '15章記載あり', '')")
            conditions.append("reg.sds_id IS NOT NULL")
        if use_sds3_cas:
            with_query.append(query_cas)
            concat_if_query.append("IF (cas.cas_numbers IS NOT NULL, CONCAT ('3章にCAS記載（', cas.cas_numbers, '）'), '')")
            conditions.append("cas.cas_numbers IS NOT NULL")
        if use_sds3_material:
            with_query.append(query_material)
            concat_if_query.append("IF (material.material_names IS NOT NULL, CONCAT ('3章に材料記載（', material.material_names, '）'), '')")
            conditions.append("material.material_names IS NOT NULL")

        condition_query = " OR ".join(conditions)

        query = f"""
        WITH
            { ",".join(with_query) }
        SELECT
            s.uuid,
            s.company_id,
            CONCAT (
                '条件に該当する: ',
                { ",".join(concat_if_query) }
            ) AS cause
        FROM
            {BIGQUERY_DATASET}.public_sds s
            { "LEFT JOIN RegulationMatches reg ON s.uuid = reg.sds_id" if use_sds15 else "" }
            { "LEFT JOIN CasMatches cas ON s.uuid = cas.sds_id" if use_sds3_cas else "" }
            { "LEFT JOIN MaterialMatches material ON s.uuid = material.sds_id" if use_sds3_material else "" }
        WHERE
            s.company_id = '{current_user.company_id}'
            AND s.deleted_at IS NULL
            AND s.status_id IN (60000, 70000, 80000)
            AND ({condition_query})
        """

        dynamic_list = crud.dynamic_list.create(db=db, obj_in=DynamicListCreate(
            company_id=current_user.company_id,
            name=body.title,
            description=body.description,
            query=query,
            is_query_ready=True,
            created_by=current_user.uuid,
        ))
        db.commit()
        return dynamic_list

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


@router.get("/{dynamic_list_id}", response_model=ReadDynamicList)
def read_dynamic_list(
    *,
    db: Session = Depends(deps.get_db),
    dynamic_list_id: int,
    current_user: User = Depends(deps.is_whitelist_ip_return_user)
) -> Any:
    try:
        dynamic_list = crud.dynamic_list.get_by_id(db=db, id=dynamic_list_id)
        if current_user.company_id != dynamic_list.company_id:
            raise ValueError("指定されたIDのDynamicListの閲覧権限がありません。")

        if not dynamic_list:
            raise ValueError("指定されたIDのDynamicListは存在しません。")

         # dynamic_list_versionが複数ある場合を処理
        dynamic_list_versions = crud.dynamic_list_version.get_by_dynamic_list_id(
            db=db, dynamic_list_id=dynamic_list.id)

        if dynamic_list_versions:
            # 複数のバージョンをdynamic_listに追加
            dynamic_list.version_details = []
            for version in dynamic_list_versions:
                version_info = {
                    "version_name": version.version_name,
                    "updated_user_id": version.updated_user_id,
                    "update_content": version.update_content,
                    "updated_at": version.updated_at
                }

                # updated_user_idに対応するuserテーブルの情報（first_name, last_name, middle_name）を取得
                updated_user = crud.user.get_by_uuid(db=db, uuid=version.updated_user_id)
                if updated_user:
                    version_info["updated_user_name"] = f"{updated_user.last_name} {updated_user.middle_name} {updated_user.first_name}"
                else:
                    version_info["updated_user_name"] = None

                # version情報をリストに追加
                dynamic_list.version_details.append(version_info)


        dynamic_list.updated_at = crud.dynamic_list_result.get_latest_update_by_list_id(
            db=db, dynamic_list_id=dynamic_list.id, company_id=current_user.company_id) or None

        return dynamic_list

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


class RequestDynamicListBody(BaseModel):
    company_name: str = Field(...)
    description: str = Field(...)
    law_regulation_text: List[str] = Field(default=[])

    @field_validator("company_name")
    def validate_company_name(cls, value):
        return escape_html(value)

    @field_validator("description")
    def validate_description(cls, value):
        return escape_html(value)


@router.post("/request", response_model=RequestDynamicListResponse)
def request_dynamic_list(
    body: RequestDynamicListBody,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
    has_permission=Depends(deps.has_check_list_request_permission),
    is_active_create_checklist_feature=Depends(deps.is_active_create_checklist_feature),
) -> Any:
    try:
        if not is_active_create_checklist_feature:
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content="403 Forbidden",
            )

        now = datetime.today().strftime("%Y.%m.%d %H:%M:%S")
        name = f"{now} ケミカンに依頼中"
        dynamic_list = crud.dynamic_list.create(db=db, obj_in=DynamicListCreate(
            company_id=current_user.company_id,
            name=name,
            description=body.description,
            query="",
            is_query_ready=False,
            created_by=current_user.uuid,
        ))
        db.commit()

        # HubSpot関連処理（業務エラーにしない）
        hubspot_url = "Error：詳細を確認してください"
        try:
            contact = api_search_contact_by_email(current_user.email)
            contact_exists = contact.total > 0

            if contact_exists:
                contact_id = contact.results[0].id
                hubspot_url = (
                    f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
                )
        except Exception as e:
            cloud_logger.log_exception(e)

        # Asanaにタスクを作成
        asana_task_url = "Error：詳細を確認してください"
        try:
            department_names = []
            for d in current_user.departments:
                department_names.append(d.name)
            
            law_regulation = "\n".join(body.law_regulation_text)
            
            task = create_checklist_request_task(
                company_name=body.company_name,
                user_name=f"{current_user.last_name} {current_user.first_name}",
                user_email=current_user.email,
                departments=' / '.join(department_names),
                position=current_user.position,
                phone=current_user.phone,
                list_name=name,
                description=body.description,
                law_regulation_text=law_regulation
            )
            
            asana_task_url = f"https://app.asana.com/0/{task['projects'][0]['gid']}/{task['gid']}"
        except Exception as e:
            cloud_logger.log_exception(e)
            sendError(
                url=settings.SLACK_WEBHOOK_URL_DYNAMIC_LIST,
                text=(
                    f"Asana APIの呼び出しに失敗しました"
                    + "\n処理: チェックリスト作成依頼"
                    + f"\n企業名: {body.company_name}"
                    + f"\nユーザー名: {current_user.last_name} {current_user.first_name}"
                    + f"\nリスト名: {name}"
                ),
            )

        # Slackにも通知を送信
        department_names = []
        for d in current_user.departments:
            department_names.append(d.name)
        law_regulation = "\n".join(body.law_regulation_text)
        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_DYNAMIC_LIST,
            text=f"チェックリストの作成リクエストがありました\n企業名: {body.company_name}\n氏名: {current_user.last_name + current_user.first_name}\nEmail: {current_user.email}\n部署名: {' / '.join(department_names)}\n役職: {current_user.position}\n電話番号: {current_user.phone}\nHubspot URL: {hubspot_url}\nAsana URL: {asana_task_url}\n\nリスト名: {name}\n詳細: {body.description}\n対象法令/細則: {law_regulation}",  # noqa
        )

        return dynamic_list

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
        )


class SuspendDynamicListBody(BaseModel):
    dynamic_list_ids: List[int] = Field(default=[])


@router.put("/suspend", response_model=CreateDynamicListResponse)
def suspend_dynamic_lists(
    *,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
    body: SuspendDynamicListBody,
    has_permission=Depends(deps.has_check_list_edit_permission),
    is_active_create_checklist_feature = Depends(deps.is_active_create_checklist_feature),
) -> Any:
    return update_dynamic_lists(db, current_user, body.dynamic_list_ids, "suspend", is_active_create_checklist_feature)



class ResumeDynamicListBody(BaseModel):
    dynamic_list_ids: List[int] = Field(default=[])


@router.put("/resume", response_model=CreateDynamicListResponse)
def resume_dynamic_lists(
    *,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
    body: ResumeDynamicListBody,
    has_permission=Depends(deps.has_check_list_edit_permission),
    is_active_create_checklist_feature = Depends(deps.is_active_create_checklist_feature),
) -> Any:
    return update_dynamic_lists(db, current_user, body.dynamic_list_ids, "resume", is_active_create_checklist_feature)


def update_dynamic_lists(
    db: Session,
    current_user: User,
    dynamic_list_ids: List[int],
    action: str,
    is_active_create_checklist_feature: bool
):
    try:
        if action not in ["suspend", "resume"]:
            raise ValueError("不正なリクエストです。")

        dynamic_lists = crud.dynamic_list.get_by_ids_and_company_id(
            db=db, ids=dynamic_list_ids, company_id=current_user.company_id
        )
        if len(dynamic_list_ids) == 0 or len(dynamic_list_ids) != len(dynamic_lists):
            raise ValueError("不正なリクエストです。")
        if not is_active_create_checklist_feature:
            exclude_dynamic_list_name = [
                "毒物及び劇物取締法の規制対象物質を含む可能性のあるSDS",
                "安衛法：ラベル表示・SDS交付の義務化対象物質（リスクアセスメント対象物質）を含む可能性のあるSDS",
                "安衛法：皮膚等障害化学物質（労働安全衛生規則第594条の２（令和６年４月１日施行））及び特別規則に基づく不浸透性の保護具等の使用義務物質を含む可能性のあるSDS",
                "安衛法：濃度基準値が設定されている対象物質を含む可能性のあるSDSのリスト（2025年10月施行分を含む）",
                "安衛法：濃度基準値が設定されている対象物質を含む可能性のあるSDSのリスト",
                "安衛法：強い変異原性が認められた化学物質を含む可能性のあるSDS",
                "安衛法：「がん原性物質」及び「がん原性に係る指針対象物質に該当する物質」を含む可能性のあるSDS",
                "化管法対象物質：令和４年度分までの排出量等の把握や令和４年度末までのSDS提供の対象",
                "化管法対象物質：令和５年度分以降の排出量等の把握や令和５年度以降のSDS提供の対象",
                "SDSの最終更新日・改訂日（作成日しか記載がない場合は作成日）から5年以上経過している可能性のあるSDS",
                "REACH規則 SVHC対象物質（第32次まで）を含む可能性のあるSDS",
            ]
            for dynamic_list in dynamic_lists:
                if not dynamic_list.name in exclude_dynamic_list_name:
                    raise ValueError("不正なリクエストです。")

        crud.dynamic_list.bulk_update(
            db=db,
            list=[{
                "id": dynamic_list.id,
                "suspended_at": datetime.now() if action == "suspend" else None
            } for dynamic_list in dynamic_lists]
        )
        db.commit()
        return JSONResponse(status_code=200, content=Translator.t('messages.success_message'), )

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'), )
