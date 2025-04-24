import os
import re
from datetime import datetime, timezone
from io import BytesIO
from typing import Any, List, Union
from zoneinfo import ZoneInfo

import xlsxwriter
from app import crud
from app.api import deps
from app.constant.enum import SourceTypeId
from app.models.dynamic_list_result import DynamicListResult
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.dynamic_list_result import (DynamicListResultCreate,
                                             DynamicListResultResponse,
                                             DynamicListResultUpdate)
from fastapi import APIRouter, Depends, Query
from fastapi.responses import JSONResponse, StreamingResponse
from sqlalchemy.orm import Session

from app.utils.translator import Translator

router = APIRouter()
cloud_logger = CloudLogger()


def utc_to_jst(utc_time):
    if utc_time is None:
        return ""
    if isinstance(utc_time, datetime):
        if utc_time.tzinfo is None:
            utc_time = utc_time.replace(tzinfo=timezone.utc)
        return utc_time.astimezone(ZoneInfo("Asia/Tokyo"))
    return ""


def find_dynamic_list_result_note(
        dynamic_list_id: int,
        dynamic_list_results: Union[List[DynamicListResult], None] = None
) -> str:
    if dynamic_list_results:
        for dynamic_list_result in dynamic_list_results:
            if dynamic_list_result.dynamic_list_id == dynamic_list_id:
                return dynamic_list_result.note
    return ""


def export_to_excel(
    dynamic_list_name: str,
    dynamic_list_id: int,
    data: List[DynamicListResult],
) -> BytesIO:
    output = BytesIO()

    workbook = xlsxwriter.Workbook(output, {'in_memory': True})
    worksheet = workbook.add_worksheet()

    headers = [
        "チェックリスト名", "PDFのファイル名", "製品名", "メモ", "要因",
        "SDS改訂日", "PDFアップロード日", "チェックリスト追加日",
        "アップロードユーザー(部署)", "担当ユーザー（部署）", "担当部署", "タグ", "URL"
    ]

    for col_num, header in enumerate(headers):
        worksheet.write(0, col_num, header)

    row_num = 1
    for item in data:
        worksheet.write(row_num, 0, dynamic_list_name)
        worksheet.write(row_num, 1, item.sds.name)
        worksheet.write(row_num, 2, " | ".join([product.name for product in item.sds.sds_products]))
        worksheet.write(row_num, 3, find_dynamic_list_result_note(dynamic_list_id=dynamic_list_id, dynamic_list_results=item.sds.dynamic_list_result))
        worksheet.write(row_num, 4, item.cause)
        worksheet.write(row_num, 5, str(item.sds.revised_at))
        worksheet.write(row_num, 6, str(utc_to_jst(item.sds.created_at)))
        worksheet.write(row_num, 7, str(utc_to_jst(item.updated_at)))
        worksheet.write(row_num, 8, f"{item.sds.created_user.last_name} {item.sds.created_user.middle_name} {item.sds.created_user.first_name} 部署: {', '.join([department.name for department in item.sds.created_user.departments])}" if item.sds.created_user else "")
        assignees_info = " / ".join([
            f"{a.user.last_name} {a.user.first_name}（{'、'.join([d.name for d in a.user.departments])}）"
            for a in item.sds.sds_assignees if a.user
        ])
        worksheet.write(row_num, 9, assignees_info)
        worksheet.write(row_num, 10, ", ".join([department.name for department in item.sds.departments]) if item.sds.departments else "")
        worksheet.write(row_num, 11, " , ".join([tag.name for tag in item.sds.tags]))
        worksheet.write(row_num, 12, f"{os.getenv('ORIGIN_URL')}/#/dashboard/dynamic/list/{item.dynamic_list_id}?uuid={item.sds.uuid}")
        row_num += 1

    workbook.close()
    output.seek(0)

    return output

@router.get(
    "/{dynamic_list_id}",
    response_model=List[DynamicListResultResponse]
)
def read_dynamic_list_result(
    *,
    dynamic_list_id: int,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
    has_permission=Depends(deps.has_check_list_read_permission),
    keyword_list: List[str] = Query(default=[]),
    order_by_name: str = Query(default=''),
    order_by_revised_at: str = Query(default=''),
    order_by_created_at: str = Query(default=''),
    order_by_updated_at: str = Query(default=''),
    pdf_name: str = Query(default=''),
    product_name: str = Query(default=''),
    note: str = Query(default=''),
    cause: str = Query(default=''),
    revised_at_start_date: str = Query(default=''),
    revised_at_end_date: str = Query(default=''),
    created_at_start_date: str = Query(default=''),
    created_at_end_date: str = Query(default=''),
    updated_at_start_date: str = Query(default=''),
    updated_at_end_date: str = Query(default=''),
    user_id_list: List[str] = Query(default=[]),
    tag_id_list: List[int] = Query(default=[]),
    department_id_list: List[str] = Query(default=[]),
    is_new_checklist: bool = Query(default=False),
    is_new_sds: bool = Query(default=False),
) -> Any:
    try:
        keyword_list = [re.escape(k.lower()) for k in keyword_list]
        dynamic_list_results = crud.dynamic_list_result.get_multi_by_dynamic_list_id_and_condition(
            db=db,
            dynamic_list_id=dynamic_list_id,
            company_id=current_user.company_id,
            keyword_list=keyword_list,
            order_by_name=order_by_name,
            order_by_revised_at=order_by_revised_at,
            order_by_created_at=order_by_created_at,
            order_by_updated_at=order_by_updated_at,
            pdf_name=pdf_name,
            product_name=product_name,
            note=note,
            cause=cause,
            revised_at_start_date=revised_at_start_date,
            revised_at_end_date=revised_at_end_date,
            created_at_start_date=created_at_start_date,
            created_at_end_date=created_at_end_date,
            updated_at_start_date=updated_at_start_date,
            updated_at_end_date=updated_at_end_date,
            user_id_list=user_id_list,
            department_id_list=department_id_list,
            tag_id_list=tag_id_list,
            is_new_checklist=is_new_checklist,
            is_new_sds=is_new_sds,
            )
        return dynamic_list_results

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t("messages.bad_request"),)

@router.get("/{dynamic_list_id}/export", tags=["exports"])
def export_dynamic_list_result(
    *,
    dynamic_list_id: int,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
    has_permission=Depends(deps.has_check_list_export_permission),
) -> Any:
    try:
        dynamic_list = crud.dynamic_list.get_by_id(db=db, id=dynamic_list_id)
        dynamic_list_results = crud.dynamic_list_result.get_multi_by_dynamic_list_id_and_company_id(
            db=db, dynamic_list_id=dynamic_list_id, company_id=current_user.company_id)

        if not dynamic_list_results:
            raise ValueError("指定されたIDのDynamicListResultは存在しません。")

        excel_data = export_to_excel(dynamic_list_name=dynamic_list.name,
                                     dynamic_list_id=dynamic_list_id, data=dynamic_list_results)
        filename = f"dynamic_list_result_{dynamic_list_id}.xlsx"

        return StreamingResponse(excel_data, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": f"attachment; filename={filename}"})

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


@router.post(
    "/{dynamic_list_id}/{sds_id}",
    response_model=DynamicListResultResponse,
)
def create_dynamic_list_result(
    *,
    dynamic_list_id: int,
    sds_id: str,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
    has_permission=Depends(deps.has_check_list_create_permission),
) -> Any:
    try:
        dynamic_list_result = crud.dynamic_list_result.get_by_dynamic_list_id_and_sds_id(
            db=db, dynamic_list_id=dynamic_list_id, sds_id=sds_id)
        if dynamic_list_result:
            raise ValueError("すでに同じIDのDynamicListResultが存在します。")

        today = datetime.now().strftime("%Y-%m-%d")
        obj_in = DynamicListResultCreate(
            dynamic_list_id=dynamic_list_id,
            sds_id=sds_id,
            company_id=current_user.company_id,
            user_id=current_user.uuid,
            source=SourceTypeId.USER.value,
            cause=f"{today} {current_user.last_name} {current_user.middle_name} {current_user.first_name} 追加",
        )
        dynamic_list_result = crud.dynamic_list_result.create(
            db=db, obj_in=obj_in)
        db.commit()

        return dynamic_list_result

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


@router.delete(
    "/{dynamic_list_id}/{sds_id}",
    response_model=DynamicListResultResponse,
)
def delete_dynamic_list_result(
    *,
    dynamic_list_id: int,
    sds_id: str,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
    has_permission=Depends(deps.has_check_list_delete_permission),
) -> Any:
    try:
        previous_dynamic_list_result = crud.dynamic_list_result.get_by_dynamic_list_id_and_sds_id(
            db=db, dynamic_list_id=dynamic_list_id, sds_id=sds_id)
        if not previous_dynamic_list_result:
            raise ValueError("指定されたIDのDynamicListResultは存在しません。")

        obj_in = DynamicListResultUpdate(
            id=previous_dynamic_list_result.id,
            dynamic_list_id=dynamic_list_id,
            sds_id=sds_id,
            company_id=current_user.company_id,
            user_id=current_user.uuid,
            source=SourceTypeId.USER.value,
            deleted_at=datetime.now(),
        )

        dynamic_list_result = crud.dynamic_list_result.update(
            db=db, obj_in=obj_in, db_obj=previous_dynamic_list_result)
        db.commit()

        return dynamic_list_result

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


@router.put("/{dynamic_list_id}/{sds_id}", response_model=DynamicListResultResponse)
def update_dynamic_list_result(
    *,
    dynamic_list_id: int,
    sds_id: str,
    obj_in: DynamicListResultUpdate,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
    has_permission=Depends(deps.has_check_list_edit_permission),
) -> Any:
    try:
        dynamic_list_result = crud.dynamic_list_result.get_by_dynamic_list_id_and_sds_id(
            db=db, dynamic_list_id=dynamic_list_id, sds_id=sds_id)

        if not dynamic_list_result:
            raise ValueError("指定されたIDのDynamicListResultは存在しません。")

        dynamic_list_result = crud.dynamic_list_result.update(
            db=db, obj_in=obj_in, db_obj=dynamic_list_result)
        db.commit()

        return dynamic_list_result

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)
