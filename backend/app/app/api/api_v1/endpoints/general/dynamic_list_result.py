import os
from datetime import datetime
import re
from io import BytesIO
from typing import Any, List, Union

from app import crud
from app.api import deps
from app.constant.enum import SourceTypeId
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.dynamic_list_result import (DynamicListResultCreate,
                                             DynamicListResultResponse,
                                             DynamicListResultUpdate)
from app.models.dynamic_list_result import DynamicListResult
from fastapi import APIRouter, Depends, Query
from fastapi.responses import JSONResponse, StreamingResponse
from openpyxl import load_workbook
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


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
    template_path = "list_export.xlsx"
    wb = load_workbook(template_path)
    ws = wb.active

    # A2セルから順々にデータを書き出す
    row_num = 2
    for item in data:
        # データのマッピング
        ws[f"A{row_num}"] = dynamic_list_name
        ws[f"B{row_num}"] = item.sds.name
        ws[f"C{row_num}"] = " | ".join(
            [product.name for product in item.sds.sds_products])
        ws[f"D{row_num}"] = find_dynamic_list_result_note(
            dynamic_list_id=dynamic_list_id, dynamic_list_results=item.sds.dynamic_list_result)
        ws[f"E{row_num}"] = item.cause
        ws[f"F{row_num}"] = item.sds.revised_at
        ws[f"G{row_num}"] = item.sds.created_at
        ws[f"H{row_num}"] = item.updated_at
        ws[f"I{row_num}"] = f"{item.sds.created_user.last_name} {item.sds.created_user.middle_name} {item.sds.created_user.first_name}  部署: {item.sds.created_user.department}" if item.sds.created_user else ""
        ws[f"J{row_num}"] = ", ".join([department.name for department in item.sds.departments]) if item.sds.departments else ""
        ws[f"K{row_num}"] = " | ".join(
            [tag.name for tag in item.sds.tags])
        ws[f"L{row_num}"] = f"{os.getenv('ORIGIN_URL')}/#/dashboard/dynamic/list/{item.dynamic_list_id}?uuid={item.sds.uuid}"

        row_num += 1

    file_stream = BytesIO()
    wb.save(file_stream)
    file_stream.seek(0)
    return file_stream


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
    status_id_list: List[int] = Query(default=[]),
    user_id_list: List[str] = Query(default=[]),
    tag_id_list: List[int] = Query(default=[]),
    department_id_list: List[str] = Query(default=[]),
    is_new: bool = Query(default=0),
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
            status_id_list=status_id_list,
            user_id_list=user_id_list,
            department_id_list=department_id_list,
            tag_id_list=tag_id_list,
            is_new=is_new,
            )
        return dynamic_list_results

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)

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
        return JSONResponse(status_code=400, content="Bad Request",)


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
        return JSONResponse(status_code=400, content="Bad Request",)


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
        return JSONResponse(status_code=400, content="Bad Request",)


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
        return JSONResponse(status_code=400, content="Bad Request",)
