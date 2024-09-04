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
from fastapi import APIRouter, Body, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()
BIGQUERY_DATASET = os.getenv("BIGQUERY_DATASET")

class ReadDynamicListsItem(BaseSchema):
    id: int
    name: str
    description: Optional[str] = None
    created_user: Optional[CreatedUser] = None
    total: int
    is_query_ready: bool
    updated_at: Optional[datetime] = None
    suspended_at: Optional[datetime] = None
    last_count: int = 0
    created_at: Optional[datetime] = None


class ReadDynamicLists(BaseSchema):
    total: int
    items: list[ReadDynamicListsItem]


class ReadDynamicList(BaseSchema):
    id: int
    name: str
    description: Optional[str] = None
    created_by: str
    total: int
    updated_at: Optional[datetime] = None
    last_count: int = 0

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
            db=db, company_id=current_user.company_id, limit=limit, skip=skip, show_all=show_all
        )

        for dl in dynamic_lists:
            dl.total = crud.dynamic_list_result.get_dynamic_list_result_count_by_list_id(
                db=db, dynamic_list_id=dl.id, company_id=current_user.company_id)
            last_updated_at = crud.dynamic_list_result.get_latest_update_by_list_id(
                db=db, dynamic_list_id=dl.id, company_id=current_user.company_id)

            # updated_at を設定
            if last_updated_at:
                dl.updated_at = last_updated_at

        total = crud.dynamic_list.count(
            db=db, company_id=current_user.company_id)

        def custom_sort(dl):
            two_weeks_ago = datetime.now() - timedelta(weeks=2)

            if dl.updated_at:
                is_new = dl.total != 0 and dl.updated_at > two_weeks_ago
            else:
                is_new = False

            new_sort = 1 if is_new else 2

            if dl.suspended_at is not None:
                suspended_sort = 3
            else:
                suspended_sort = 1

            if not dl.is_query_ready:
                query_ready_sort = 2
            else:
                query_ready_sort = 1

            return (
                suspended_sort,
                query_ready_sort,
                new_sort,
                -dl.updated_at.timestamp() if dl.updated_at else datetime.min.timestamp(),
                -dl.created_at.timestamp(),
                -dl.total
            )

            return (new_sort, -dl.updated_at.timestamp() or datetime.min.timestamp(), -dl.created_at.timestamp(), -dl.total)

        dynamic_lists.sort(key=custom_sort)

        return ReadDynamicLists(total=total, items=dynamic_lists)

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


def replace_special_characters(value):
    # 特殊記号のパターン（英数字とスペース以外の全ての文字）
    special_characters_pattern = re.compile(r"[^\w\s]", re.UNICODE)
    return special_characters_pattern.sub(" ", value)


@router.post("", response_model=CreateDynamicListResponse)
def create_dynamic_list(
    *,
    db: Session = Depends(deps.get_db),
    law_regulation_ids: list[str] = Body(default=[]),
    extraction_targets: list[str] = Body(default=[]),
    title: str = Body(default="", min_length=1),
    description: str = Body(default="", min_length=1),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
) -> Any:
    try:
        law_id_set = set()
        regulation_id_set = set()
        law_regulation_map = {}
        for law_regulation_id in law_regulation_ids:
            law_id, regulation_id = law_regulation_id.split("-")
            law_id_set.add(law_id)
            if not regulation_id == "all":
                regulation_id_set.add(regulation_id)

            if law_id not in law_regulation_map:
                law_regulation_map[law_id] = set()
            law_regulation_map[law_id].add(regulation_id)

        use_sds3_cas = "section3Cas" in extraction_targets
        use_sds3_material = "section3Material" in extraction_targets
        use_sds15 = "section15" in extraction_targets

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
            name=title,
            description=description,
            query=query,
            is_query_ready=True,
            created_by=current_user.uuid,
        ))
        db.commit()
        return dynamic_list

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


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
        dynamic_list.total = crud.dynamic_list_result.get_dynamic_list_result_count_by_list_id(
            db=db, dynamic_list_id=dynamic_list.id, company_id=current_user.company_id)
        dynamic_list.updated_at = crud.dynamic_list_result.get_latest_update_by_list_id(
            db=db, dynamic_list_id=dynamic_list.id, company_id=current_user.company_id) or None

        return dynamic_list

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/request", response_model=RequestDynamicListResponse)
def request_dynamic_list(
    db: Session = Depends(deps.get_db),
    company_name: str = Body(...),
    description: str = Body(...),
    law_regulation_text: list[str] = Body(default=[]),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
    has_permission=Depends(deps.has_check_list_request_permission),
) -> Any:
    """

    """

    try:
        now = datetime.today().strftime("%Y.%m.%d %H:%M:%S")
        name = f"{now} ケミカンに依頼中"
        dynamic_list = crud.dynamic_list.create(db=db, obj_in=DynamicListCreate(
            company_id=current_user.company_id,
            name=name,
            description=description,
            query="",
            is_query_ready=False,
            created_by=current_user.uuid,
        ))
        db.commit()

        hubspot_url = "Error：詳細を確認してください"
        # HubSpot関連処理（業務エラーにしない）
        try:
            contact = api_search_contact_by_email(current_user.email)
            contact_exists = contact.total > 0

            if contact_exists:
                contact_id = contact.results[0].id
                hubspot_url = (
                    f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
                )
        except:
            sendError(
                url=settings.SLACK_WEBHOOK_URL_DYNAMIC_LIST,
                text=(
                    f"HubSpot APIの呼び出しに失敗しました"
                    + "\n処理: チェックリスト作成依頼"
                    + f"\n企業名: {company_name}"
                    + f"\nユーザー名: {current_user.last_name} {current_user.first_name}"
                    + f"\nリスト名: {name}"
                ),
            )

        department_names = []
        for d in current_user.departments:
            department_names.append(d.name)
        law_regulation = "\n".join(law_regulation_text)
        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_DYNAMIC_LIST,
            text=f"チェックリストの作成リクエストがありました\n企業名: {company_name}\n氏名: {current_user.last_name + current_user.first_name}\nEmail: {current_user.email}\n部署名: {' / '.join(department_names)}\n役職: {current_user.position}\n電話番号: {current_user.phone}\nHubspot URL: {hubspot_url}\n\nリスト名: {name}\n詳細: {description}\n対象法令/細則: {law_regulation}",  # noqa
        )

        return dynamic_list

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.put("/suspend", response_model=CreateDynamicListResponse)
def suspend_dynamic_lists(
    *,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
    dynamic_list_ids: List[int] = Body(default=[], embed=True),
    has_permission=Depends(deps.has_check_list_edit_permission),
) -> Any:
    return update_dynamic_lists(db, current_user, dynamic_list_ids, "suspend")


@router.put("/resume", response_model=CreateDynamicListResponse)
def resume_dynamic_lists(
    *,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
    dynamic_list_ids: List[int] = Body(default=[], embed=True),
    has_permission=Depends(deps.has_check_list_edit_permission),
) -> Any:
    return update_dynamic_lists(db, current_user, dynamic_list_ids, "resume")


def update_dynamic_lists(
    db: Session,
    current_user: User,
    dynamic_list_ids: List[int],
    action: str
):
    try:
        if action not in ["suspend", "resume"]:
            raise ValueError("不正なリクエストです。")

        dynamic_lists = crud.dynamic_list.get_by_ids_and_company_id(
            db=db, ids=dynamic_list_ids, company_id=current_user.company_id
        )
        if len(dynamic_list_ids) == 0 or len(dynamic_list_ids) != len(dynamic_lists):
            raise ValueError("不正なリクエストです。")

        crud.dynamic_list.bulk_update(
            db=db,
            list=[{
                "id": dynamic_list.id,
                "suspended_at": datetime.now() if action == "suspend" else None
            } for dynamic_list in dynamic_lists]
        )
        db.commit()
        return JSONResponse(status_code=200, content="successful", )

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request", )
