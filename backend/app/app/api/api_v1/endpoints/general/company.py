import base64
import datetime
import os
import traceback
from typing import Any, List, Optional, Set, Dict
import csv
from tempfile import mkdtemp, gettempdir
import json
import uuid as uuid_lib
import re
import pandas
import unicodedata

import requests
from app import crud, schemas
from app.libs.date_utils import format_date, parse_date
from app.api import deps
from app.api.api_v1.endpoints.general.companies import users
from app.api.api_v1.endpoints.general.companies import tags
from app.constant.constant import LIMIT
from app.constant.enum import LanguageId, Permission, PlanId, StatusId, RoleId
from app.core.config import settings
from app.models.company import Company
from app.models.user import User
from app.models.department import Department
from app.models.tag import Tag
from app.models.sds import Sds
from app.plugin.cloud_logger import CloudLogger
from app.plugin.hubspot import (api_search_contact_by_email,
                                api_update_contact_status, create_new_contact)
from app.plugin.slack import sendError, sendSlackNotification
from app.plugin.aws import send_email
from app.schemas import DepartmentCreate
from app.schemas.company import CompanyUpdate
from app.schemas.sds import SdsCreate, SdsUpdateName, SdsUpdateAssessedDate, SdsUpdateSupplierConfirmedDate
from app.schemas.sds_assignee import SdsAssigneeCreate
from app.schemas.sds_department import SdsDepartmentCreate
from app.schemas.sds_section8 import SdsSection8Create
from app.schemas.sds_section14 import SdsSection14Create
from app.schemas.sds_tag import SdsTagCreate
from app.schemas.sds_product_code import SdsProductCodeCreate
from app.schemas.sds_type import SdsTypeCreate
from app.schemas.whitelist_ip import WhitelistIpCreate
from app.utils.permission import verify_permission
from app.utils.regex import disallow_characters
from app.utils.sanatizer import escape_html
from fastapi import (APIRouter, BackgroundTasks, Body, Depends, Form,
                     HTTPException, Path, Query, status)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse, FileResponse, Response
from pydantic import BaseModel, Field, field_validator
from pydantic.networks import IPvAnyAddress
from sqlalchemy.orm import Session
from typing_extensions import TypedDict

from app.utils.translator import Translator
from app.utils.convert_character import normalize_for_comparison

router = APIRouter()
cloud_logger = CloudLogger()

router.include_router(users.router, prefix="/{company_id}/users", tags=["company_users"])
router.include_router(tags.router, prefix="/{company_id}/tags", tags=["company_tags"])


class GetPaymentMethodsDataUnitCardChecks(BaseModel):
    address_line1_check: Any = None
    address_postal_code_check: Any = None
    cvc_check: str


class GetPaymentMethodsDataUnitCardNetworks(BaseModel):
    available: List[str]
    preferred: Any = None


class GetPaymentMethodsDataUnitCardThreeDSecureUsage(BaseModel):
    supported: bool


class GetPaymentMethodsDataUnitCard(BaseModel):
    brand: str
    checks: GetPaymentMethodsDataUnitCardChecks
    country: str
    exp_month: int
    exp_year: int
    fingerprint: str
    funding: str
    generated_from: Any = None
    last4: str
    networks: GetPaymentMethodsDataUnitCardNetworks
    three_d_secure_usage: GetPaymentMethodsDataUnitCardThreeDSecureUsage
    wallet: Any = None


class GetPaymentMethodsDataUnitBillingDetailsAddress(BaseModel):
    city: str
    country: str
    line1: str
    line2: str
    postal_code: str
    state: str


class GetPaymentMethodsDataUnitBillingDetails(BaseModel):
    address: GetPaymentMethodsDataUnitBillingDetailsAddress
    email: str
    name: str
    phone: str


class GetPaymentMethodsDataUnit(BaseModel):
    id: str
    object: str
    billing_details: GetPaymentMethodsDataUnitBillingDetails
    card: GetPaymentMethodsDataUnitCard
    created: int
    customer: str
    livemode: bool
    metadata: Any = None
    type: str


class GetPaymentMethods(BaseModel):
    object: str
    data: List
    has_more: bool
    url: str


class ExportOperation(TypedDict):
    name: str
    formats: Optional[List[str]]
    selectable_character_code: bool


class GetCompanyExportOperations(TypedDict):
    normal: list[ExportOperation]
    custom: Optional[list[ExportOperation]]


class GetCompanySdsResponse(BaseModel):
    sds: schemas.sds.SdsResponse


class GetCompanySdsesResponse(BaseModel):
    sdses: List[schemas.sds.SdsResponse]


class GetCompanySdsesCount(BaseModel):
    total: int


class CreateCompanySdsesResponse(BaseModel):
    sdses: List[schemas.sds.SdsResponse]


class UpdateSdsResponse(BaseModel):
    sds: schemas.sds.SdsResponse


class DeleteCompanySdsesResponse(BaseModel):
    sdses: List[schemas.sds.SdsResponse]


@router.get("/{company_id}", response_model=schemas.Company)
def get_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        company = crud.company.get_by_uuid(db=db, uuid=company_id,)

        if company is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        return company

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


@router.get("/{company_id}/departments", response_model=List[schemas.DepartmentResponse])
def get_company_departments(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        return crud.department.get_by_company_id(db=db, company_id=company_id)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


class CreateCompanyDepartmentBody(BaseModel):
    name: str = Field(default="", min_length=1, pattern=disallow_characters([","]))

    @field_validator("name")
    def name_validator(cls, value):
        return escape_html(value)

@router.post("/{company_id}/departments", response_model=schemas.DepartmentResponse)
def create_company_department(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    body: CreateCompanyDepartmentBody,
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_department_create_permission),
) -> Any:
    try:
        same_department = crud.department.get_by_name(db=db, name=body.name, company_id=company_id)
        if same_department:
            return JSONResponse(status_code=400, content=Translator.t('messages.duplicate_department'),)

        dept = DepartmentCreate(
            name=body.name,
            company_id=company_id,
        )

        department = crud.department.create(db=db, obj_in=dept)
        db.commit()

        return department

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


class UpdateCompanyDepartmentBody(BaseModel):
    name: str = Field(default="", min_length=1, pattern=disallow_characters([","]))

    @field_validator("name")
    def name_validator(cls, value):
        return escape_html(value)


@router.put("/{company_id}/departments/{department_id}", response_model=schemas.DepartmentResponse)
def update_company_department(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    department_id: str = "",
    body: UpdateCompanyDepartmentBody,
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_department_edit_permission),
) -> Any:
    try:
        dept = crud.department.get_by_uuid(db=db, department_id=department_id, company_id=company_id)
        if dept is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'), )

        same_department = crud.department.get_by_name(db=db, name=body.name, company_id=company_id)
        if same_department:
            return JSONResponse(status_code=400, content=Translator.t('messages.duplicate_department'), )

        obj_in = schemas.DepartmentUpdate(
            uuid=department_id,
            name=body.name,
            company_id=company_id,
        )

        department = crud.department.update(db=db, db_obj=dept, obj_in=obj_in)
        db.commit()

        return department

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


@router.delete("/{company_id}/departments/{department_id}", response_model=schemas.DepartmentResponse)
def delete_company_department(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    department_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_department_delete_permission),
) -> Any:
    try:
        department = crud.department.get_by_uuid(db=db, department_id=department_id, company_id=company_id)
        if department is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)

        belong_users = crud.user.get_active_user_by_department_id(db=db, company_id=company_id, department_id=department_id)
        belong_sdses = crud.sds.get_active_sdses_by_department_id(db=db, company_id=company_id, department_id=department_id)

        if belong_users or belong_sdses:
            return JSONResponse(status_code=400, content=Translator.t('messages.department_delete_error'),)

        department = crud.department.delete(db=db, department_id=department_id, company_id=company_id)
        db.commit()

        return department

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


@router.get("/{company_id}/whitelist_ips", response_model=schemas.WhitelistIp)
def get_company_whitelist_ips(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    is_active_ip_address_feature=Depends(deps.is_active_ip_address_feature),
) -> Any:
    try:
        if not is_active_ip_address_feature:
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content="403 Forbidden",
            )

        whitelist_ips = crud.whitelist_ip.get_multi_by_company_id(
            db=db, company_id=company_id
        )

        res = jsonable_encoder(whitelist_ips)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


class UpdateCompanyBody(BaseModel):
    name: str = Field(min_length=1)
    phone: str = Field(min_length=1)

    @field_validator("name")
    def name_validator(cls, value):
        return escape_html(value)

    @field_validator("phone")
    def phone_validator(cls, value):
        return escape_html(value)


@router.put(
    "/{company_id}", response_model=schemas.company.CompanyResponse,
)
def update_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = Path(...),
    body: UpdateCompanyBody,
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_company_edit_permission),
) -> Any:
    """
    Args:
        name(str): companyテーブルのname。
        phone(str): companyテーブルのphone。フォーマットは+81312345678

    Returns:
        schemas.Company : schemas.Company Object

    Note:
        企業の基本情報をアップデート
    """
    try:
        # DB上の企業データと照合する
        prev_company = crud.company.get_by_uuid(db=db, uuid=company_id,)
        # DBに存在しなければエラー
        if prev_company is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)

        obj_in_company = CompanyUpdate(
            name=body.name,
            phone=body.phone,
            uuid=prev_company.uuid,
            customer_id=prev_company.customer_id,
            plan_id=prev_company.plan_id,
            subscription_id=prev_company.subscription_id,
            next_paid_at=prev_company.next_paid_at,
            subscribed_at=prev_company.subscribed_at,
            renewed_at=prev_company.renewed_at,
            deleted_at=prev_company.deleted_at,
        )

        # DBのアップデート
        next_company = crud.company.update(
            db, db_obj=prev_company, obj_in=obj_in_company,
        )

        db.commit()

        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


class CreateCompanyWhitelistIpBody(BaseModel):
    name: str = Field(default="")
    ip_address: IPvAnyAddress = Field(...)

    @field_validator("name")
    def name_validator(cls, value):
        return escape_html(value)


@router.post("/{company_id}/whitelist_ips", response_model=schemas.WhitelistIp)
def create_company_whitelist_ip(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    body: CreateCompanyWhitelistIpBody,
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_allowed_ip_address_create_permission),
    is_active_ip_address_feature=Depends(deps.is_active_ip_address_feature),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        ip_address(str): whitelist_ipテーブルのip_address。
    Returns:
        None
    """
    try:
        if not is_active_ip_address_feature:
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content="403 Forbidden",
            )

        whitelist_ip = crud.whitelist_ip.get_by_company_id_and_ip_address(
            company_id=company_id, ip_address=body.ip_address.exploded, db=db
        )
        if whitelist_ip:
            return JSONResponse(status_code=400, content=Translator.t('messages.already_registered_ip'),)
        elif (
            client_ip != body.ip_address.exploded
            and len(
                crud.whitelist_ip.get_multi_by_company_id(
                    company_id=company_id, db=db)
            )
            == 0
        ):
            return JSONResponse(
                status_code=400, content=Translator.t('messages.first_ip_mismatch'),
            )
        whitelist_ip_in = WhitelistIpCreate(
            ip_address=body.ip_address.exploded, company_id=company_id, name=body.name,
        )
        whitelist_ip = crud.whitelist_ip.create(db, obj_in=whitelist_ip_in)

        db.commit()

        return whitelist_ip

    except HTTPException as e:
        db.rollback()
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content=e.detail,)
    except Exception:
        db.rollback()
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


@router.delete(
    "/{company_id}/whitelist_ips/{ip_address}", response_model=schemas.WhitelistIp
)
def delete_company_whitelist_ip(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    ip_address: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_allowed_ip_address_delete_permission),
    is_active_ip_address_feature=Depends(deps.is_active_ip_address_feature),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        ip_address(str): 削除するIPアドレス
    Returns:
        None
    """
    try:
        if not is_active_ip_address_feature:
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content="403 Forbidden",
            )

        if ip_address is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)

        whitelist_ip = crud.whitelist_ip.delete(
            db, company_id=company_id, ip_address=ip_address
        )

        db.commit()

        return whitelist_ip

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


@router.delete(
    "/{company_id}", response_model=schemas.company.Company,
)
def delete_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = Path(...),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_company_delete_permission),
) -> Any:
    """
    Args: company_id(str): companyテーブルのuuid。

    Returns: None

    Note:
        フリープランのみ削除を受け付ける
        stripe上の顧客データ(cus_xxxxxxx)は残しておくが、クレジットカード情報は削除する
    """
    try:
        # DB上の企業データと照合する
        prev_company = crud.company.get_by_uuid(db=db, uuid=company_id,)
        # DBに存在しなければエラー
        if prev_company is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)
        # 有料アカウントならエラー
        if prev_company.plan_id >= PlanId.PAID_100:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)

        # companyテーブルのplan_idをFREEにして、deleted_atにフラグを立てる
        obj_in_company = CompanyUpdate(
            uuid=prev_company.uuid,
            name=prev_company.name,
            phone=prev_company.phone,
            customer_id=prev_company.customer_id,
            plan_id=PlanId.FREE,
            next_paid_at=None,
            subscribed_at=None,
            renewed_at=None,
            subscription_id="",
            deleted_at=datetime.datetime.now(),
        )

        # DBのアップデート: 企業に属するuser,departmentにdeleted_atのフラグをつけてから, companyのdelted_atを更新する
        crud.user.delete_company_users(
            db, company_id=prev_company.uuid,
        )
        crud.department.delete_company_departments(
            db, company_id=prev_company.uuid,
        )
        # comanyに登録されたホワイトリストIPアドレスを削除する
        crud.whitelist_ip.delete_company_whitelist_ips(
            db, company_id=prev_company.uuid,
        )
        crud.company_active_feature.delete_all_by_company_id(db, company_id=prev_company.uuid)

        next_company = crud.company.update(
            db, db_obj=prev_company, obj_in=obj_in_company,
        )

        db.commit()

        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)



class PostSdsBody(BaseModel):
    department_id_list: List[str] = Field(default=[])
    sds_list: List[schemas.SdsFileWithTag] = Field(default=[])


@router.post("/{company_id}/sdses", response_model=CreateCompanySdsesResponse)
async def post_sdses(
    *,
    background_tasks: BackgroundTasks,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    body: PostSdsBody,
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_sds_upload_permission),
) -> Any:
    """
    Args: company_id(str): companyテーブルのuuid。
    Form: sds_list(list[UploadFile]): スキャンするファイルのデータ
    Returns: None
    Note:
        スキャンする前に、現在アップロードしているSDSの件数をカウントして、上限に達していたらエラーを返す。フロントでも制御する予定
        Cloud Storageに読み取るSDSをアップロードする
    """
    try:
        company = crud.company.get_by_uuid(db=db, uuid=company_id)
        if company is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'), )
        # ファイルの数をカウントする
        count_sdses = crud.sds.count_sdses(db=db, company_id=company_id)
        # プランごとに設定されたファイル数を超えていたらエラー
        if count_sdses + len(body.sds_list) > PlanId(company.plan_id).to_max_upload():
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)

        # 他部署を登録する場合は他部署SDS編集権限をもっていなければエラー
        current_user_department_id_list = [d.uuid for d in current_user.departments]
        is_other_department = any(
            [department_id not in current_user_department_id_list for department_id in body.department_id_list]
        )
        user_permissions = [p.id for p in current_user.role.permissions]
        if is_other_department and not verify_permission([Permission.SDS_EDIT_OTHER_DEPARTMENT], user_permissions):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=Translator.t('messages.unauthorized_role'),
            )

        obj_in_sds_list: list[SdsCreate] = []
        obj_in_sds_assignee_list: list[SdsAssigneeCreate] = []
        obj_in_tag_list: list[SdsTagCreate] = []
        hash_matches = get_hash_matches(db=db, sds_list=body.sds_list)

        for sdsItem in body.sds_list:
            # アップロードするデータを初期化
            sds_uuid: str = sdsItem.sds_uuid
            timestamp: int = sdsItem.timestamp
            note: str = sdsItem.note
            
            # DBに保存
            sds = SdsCreate(
                id=0,
                uuid=sds_uuid,
                company_id=company_id,
                deleted_at=None,
                name=sdsItem.filename,
                replaced_name=sdsItem.replaced_name,
                timestamp=timestamp,
                created_by=current_user.uuid,
                updated_by=current_user.uuid,
                published_at=None,
                revised_at=None,
                status_id=StatusId.ASSORT_DONE,
                note=note,
                admin_note="",
                sds_products=[],
                sds_section8_list=[
                    SdsSection8Create(
                        sds_id=sds_uuid,
                        skin_protection='-',
                        deleted_at=None,
                    ),
                ],
                sds_section14=SdsSection14Create(
                    sds_id=sds_uuid, un_number="", deleted_at=None
                ),
                sds_type=SdsTypeCreate(
                    sds_id=sds_uuid,
                    language_id=LanguageId.JA,
                    fee=0,
                    is_embedded=False,
                    deleted_at=None,
                ),
            )
            obj_in_sds_list.append(sds)
            obj_in_sds_assignee_list.append(SdsAssigneeCreate(
                sds_id=sds_uuid,
                user_id=current_user.uuid,
            ))
            if sdsItem.tags is not None:
                for item in sdsItem.tags:
                    if crud.tag.is_company_tag(db=db, tag_id=item.id, company_id=company_id):
                        sdsTag = SdsTagCreate(
                            company_id=company_id,
                            sds_id=sds_uuid,
                            tag_id=item.id
                        )
                        obj_in_tag_list.append(sdsTag)

        sdses = crud.sds.create_bulk(db=db, list_obj_in=obj_in_sds_list)
        crud.sds_assignee.create_bulk(db=db, list_obj_in=obj_in_sds_assignee_list)
        sdsTag = crud.sdsTag.create_bulk(db=db, list_obj_in=obj_in_tag_list)
        company = crud.company.get_by_uuid(db=db, uuid=company_id)
        if company is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)
        company_departments = []
        if body.department_id_list:
            # 部署に紐づける
            company_departments = crud.department.get_by_company_id(db, company_id=company_id)
            company_department_id_set = {d.uuid for d in company_departments}
            if not body.department_id_list:
                return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)

            for d_in in body.department_id_list:
                if d_in not in company_department_id_set:
                    return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)

            for sds in sdses:
                list_obj_in = [
                    SdsDepartmentCreate(
                        department_id=department_id,
                        sds_id=sds.uuid,
                    )
                    for department_id in body.department_id_list
                ]
                crud.sds_department.create_bulk(db, list_obj_in=list_obj_in)

        # Process hash matches
        for sds_uuid, matching_sds in hash_matches.items():
            matching_sdses = [s for s in sdses if s.uuid == sds_uuid]
            for sds in matching_sdses:
                perform_sds_deep_copy(db=db, target_sds=sds, source_sds=matching_sds)

        hubspot_url = "Error：詳細を確認してください"
        # HubSpot関連処理（業務エラーにしない）
        try:
            contact = api_search_contact_by_email(current_user.email)
            contact_exists = contact.total > 0
            if contact_exists:
                contact_id = contact.results[0].id
                contact = api_update_contact_status(
                    contact_id=contact_id, status="OPEN"
                )
                hubspot_url = (
                    f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
                )
            else:
                service_name = "無料プラン"
                contact = create_new_contact(
                    mail=current_user.email,
                    company=company.name,
                    phone=current_user.phone,
                    firstname=current_user.first_name,
                    lastname=current_user.last_name,
                    position=current_user.position,
                    department="/".join([d.name for d in company_departments]),
                    service_name=service_name,
                )

                if contact is not None:
                    contact_id = contact.id
                    contact = api_update_contact_status(
                        contact_id=contact_id, status="OPEN"
                    )
                    hubspot_url = (
                        f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
                    )
        except:
            sendError(
                url=settings.SLACK_WEBHOOK_URL_SDS,
                text=(Translator.t('messages.hubspot_sds_upload_failure').format(company.name, company.uuid, ', '.join([sds.uuid for sds in sdses])))
        )

        text = Translator.t('messages.sds_upload_success').format(company.name, PlanId(company.plan_id).to_string(), len(body.sds_list), current_user.last_name + current_user.first_name, hubspot_url)
        # 無料プランの場合はアップロードされたSDSを通知する
        if company.plan_id == PlanId.FREE:
            text += Translator.t('messages.uploaded_sds')
            for sds in sdses:
                text += f"  - {sds.name}"

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_SDS,
            text=text,
        )

        db.commit()

        return JSONResponse(content=jsonable_encoder({"sdses": sdses}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)




@router.post(
    "/{company_id}/get_signed_url",
    response_model=list[schemas.SdsFile],
)
async def post_sds_get_signed_url(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_list: list[schemas.SdsFile],
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_sds_upload_permission),
) -> Any:
    """
    Args: company_id(str): UUID of the company.
    Form: sds_list(list[SdsFile]): Metadata of the files to scan.
    Returns: Adds a signed URL for Cloud Storage to SdsFileList.
    Note:
        Before scanning, count the current number of uploaded SDS files.
        If the limit is reached, return an error. This is also controlled on the frontend.
        Obtain a signed URL for uploading to Cloud Storage.
    """
    try:
        # Count the number of files
        count_sdses = crud.sds.count_sdses(db=db, company_id=company_id)
        # If the number exceeds the plan limit, return an error
        if count_sdses + len(sds_list) > PlanId(company.plan_id).to_max_upload():
            return JSONResponse(status_code=400, content=Translator.t('messages.upload_limit_exceeded'),)

        res = []
        for sds in sds_list:
            # Extract file extension
            _, ext = os.path.splitext(sds.replaced_name)
            ext = ext.lower()
            if ext != '.pdf':
                return JSONResponse(status_code=400, content="Only PDF files are allowed")

            metadata = {
                "x-goog-meta-sds_uuid": sds.sds_uuid,
                "x-goog-meta-timestamp": str(sds.timestamp),
                "x-goog-meta-company_id": company_id,
            }
            # Enforce Content-Type to 'application/pdf'
            content_type = 'application/pdf'
            gcs_signed_url = crud.crud_storage.put_signed_url(
                metadata=metadata,
                filepath=f"sds/{company_id}/{sds.timestamp}.{sds.replaced_name}",
                filename=f"{sds.replaced_name}",
                content_type=content_type  # Add content_type parameter
            )
            sds.gcs_signed_url = gcs_signed_url
            res.append(sds)
        return res

    except Exception as e:
        print(e)
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)

@router.post(
    "/{company_id}/sdses/{sds_id}/attachments/get_signed_url",
    response_model=list[schemas.SdsAttachment],
)
async def post_sds_attachment_get_signed_url(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_id: str = "",
    attachments: list[schemas.SdsAttachment],
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_sds_upload_permission),
) -> Any:
    try:
        res = []
        for attachment in attachments:
            metadata = {
                "x-goog-meta-sds_uuid": sds_id,
                "x-goog-meta-company_id": company_id,
                "x-goog-meta-attachment_uuid": attachment.uuid,
            }
            gcs_signed_url = crud.crud_storage.put_signed_url(
                metadata=metadata,
                filepath=f"{company_id}/{sds_id}/{attachment.uuid}",
                filename=f"{attachment.uuid}",
                content_type=f"{attachment.mime_type}",
                bucket_name=f"{settings.GOOGLE_STORAGE_BUCKET_SDS_ATTACHMENT}"
            )
            attachment.gcs_signed_url = gcs_signed_url
            res.append(attachment)
        return res

    except Exception as e:
        print(e)
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)

class UpdateCompanySdsesBody(BaseModel):
    sds_uuid_list: List[str] = Field(...)
    add_department_id_list: List[str] = Field(default=[])
    add_tag_id_list: List[int] = Field(default=[])
    delete_department_id_list: List[str] = Field(default=[])
    delete_tag_id_list: List[int] = Field(default=[])
    is_selected_whole_sdses: bool = Field(default=False)
    order_by_created_at: str = Field(default='')
    order_by_revised_at: str = Field(default='')
    order_by_name: str = Field(default='')
    order_by_status: str = Field(default='')
    is_selected_whole_sdses: bool = Field(default=False)
    order_by_supplier_confirmed_at: str = Field(default='')
    keyword_list: List[str] = Field(default=[])
    status_id_list: List[int] = Field(default=[])
    order_by_created_at: str = Field(default='')
    order_by_revised_at: str = Field(default='')
    order_by_name: str = Field(default='')
    order_by_status: str = Field(default='')
    user_id_list: List[str] = Field(default=[])
    tag_id_list: List[int] = Field(default=[])
    department_id_list: List[str] = Field(default=[])
    dynamic_list_id_list: List[int] = Field(default=[])
    sds_name: str = Field(default='')
    product_name: str = Field(default='')
    revised_at_start_date: Optional[str] = Field(default='')
    revised_at_end_date: Optional[str] = Field(default='')
    created_at_start_date: Optional[str] = Field(default='')
    created_at_end_date: Optional[str] = Field(default='')
    has_product: bool = Field(default=False)
    has_section1: bool = Field(default=False)
    has_section2: bool = Field(default=False)
    has_section3: bool = Field(default=False)
    has_section8: bool = Field(default=False)
    has_section8_acgih: bool = Field(default=False)
    has_section8_jsoh: bool = Field(default=False)
    has_section8_dnel_dmel: bool = Field(default=False)
    has_section9: bool = Field(default=False)
    has_section14: bool = Field(default=False)
    has_section15: bool = Field(default=False)
    has_assistant_log_cannot_analysis: bool = Field(default=False)
    has_assistant_log_reconfirmation: bool = Field(default=False)
    is_latest_only: bool = Field(default=False)

@router.put("/{company_id}/sdses")
def update_company_sdses(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    body: UpdateCompanySdsesBody,
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.get_current_active_user),
    has_permission=Depends(deps.has_sds_read_permission),
) -> Any:
    try:
        # 追加と削除は同時には行わないため、どちらも値がある場合はエラー
        if (
            body.add_department_id_list and body.delete_department_id_list
        ) or (
            body.add_tag_id_list and body.delete_tag_id_list
        ):
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)
        if not body.is_selected_whole_sdses and not body.sds_uuid_list:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)
        if not body.is_selected_whole_sdses:
            sdses = crud.sds.get_sdses_by_uuid(
                db=db,
                uuid_list=body.sds_uuid_list,
                with_departments=True,
                with_tags=True,
            )
        else:
            status_id_list = body.status_id_list
            if len(status_id_list) == 0:
                status_id_list = StatusId.to_list()
            sdses = crud.sds.get_sdses(
                db,
                company_id=company_id,
                status_id_list=status_id_list,
                user_id_list=body.user_id_list,
                department_id_list=body.department_id_list,
                tag_id_list=body.tag_id_list,
                dynamic_list_id_list=body.dynamic_list_id_list,
                order_by_created_at=body.order_by_created_at,
                order_by_revised_at=body.order_by_revised_at,
                order_by_name=body.order_by_name,
                order_by_status=body.order_by_status,
                order_by_supplier_confirmed_at=body.order_by_supplier_confirmed_at,
                keyword_list=body.keyword_list,
                order_by_assessed_at=body.order_by_assessed_at,
                sds_name=body.sds_name,
                product_name=body.product_name,
                revised_at_start_date=body.revised_at_start_date,
                revised_at_end_date=body.revised_at_end_date,
                created_at_start_date=body.created_at_start_date,
                created_at_end_date=body.created_at_end_date,
                has_product=body.has_product,
                has_section1=body.has_section1,
                has_section2=body.has_section2,
                has_section3=body.has_section3,
                has_section8=body.has_section8,
                has_section8_acgih=body.has_section8_acgih,
                has_section8_jsoh=body.has_section8_jsoh,
                has_section8_dnel_dmel=body.has_section8_dnel_dmel,
                has_section9=body.has_section9,
                has_section14=body.has_section14,
                has_section15=body.has_section15,
                has_assistant_log_cannot_analysis=body.has_assistant_log_cannot_analysis, # noqa E501
                has_assistant_log_reconfirmation=body.has_assistant_log_reconfirmation, # noqa E501
                is_order_by_desc=True,
                is_latest_only=body.is_latest_only,
                limit=None,
            )
        if not sdses:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)

        # current_user.role becomes None without db.refresh
        db.refresh(current_user)

        request_department_id_list = body.add_department_id_list + body.delete_department_id_list
        current_user_department_id_list = [d.uuid for d in current_user.departments]
        has_other_department = any(
            [department_id not in current_user_department_id_list for department_id in request_department_id_list]
        )
        user_permissions = [p.id for p in current_user.role.permissions]
        if has_other_department and not verify_permission([Permission.SDS_EDIT_OTHER_DEPARTMENT], user_permissions):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=Translator.t('messages.unauthorized_role'),
            )

        sds_ids = [s.uuid for s in sdses]

        # 担当部署の削除
        if body.delete_department_id_list:
            delete_departments = crud.department.get_by_uuid_list(db=db, company_id=company_id, department_id_list=body.delete_department_id_list)
            if delete_departments:
                crud.sds_department.delete_by_sds_id_list_and_department_id_list(
                    db, sds_id_list=sds_ids, department_id_list=[d.uuid for d in delete_departments]
                )

        # タグの削除
        if body.delete_tag_id_list:
            delete_tags = crud.tag.get_by_id_list(db, company_id=company_id, id_list=body.delete_tag_id_list)
            if delete_tags:
                crud.sdsTag.delete_by_sds_id_list_and_tag_id_list(
                    db, sds_id_list=sds_ids, tag_id_list=[t.id for t in delete_tags]
                )

        # 担当部署の追加
        if body.add_department_id_list:
            add_departments = crud.department.get_by_uuid_list(db=db, company_id=company_id, department_id_list=body.add_department_id_list)
            add_department_ids = [d.uuid for d in add_departments]
            sds_department_create_list = []
            for sds in sdses:
                sds_department_ids = [d.uuid for d in sds.departments]
                # 既に追加されている部署は追加しない
                for department_id in add_department_ids:
                    if department_id not in sds_department_ids:
                        sds_department_create_list.append(SdsDepartmentCreate(
                            department_id=department_id,
                            sds_id=sds.uuid,
                        ))
            if sds_department_create_list:
                crud.sds_department.create_bulk(db, list_obj_in=sds_department_create_list)

        # タグの追加
        if body.add_tag_id_list:
            add_tags = crud.tag.get_by_id_list(db, company_id=company_id, id_list=body.add_tag_id_list)
            add_tag_ids = [t.id for t in add_tags]
            sds_tag_create_list = []
            for sds in sdses:
                sds_tag_ids = [t.id for t in sds.tags]
                # 既に追加されているタグは追加しない
                for tag_id in add_tag_ids:
                    if tag_id not in sds_tag_ids:
                        sds_tag_create_list.append(SdsTagCreate(
                            company_id=company_id,
                            sds_id=sds.uuid,
                            tag_id=tag_id,
                        ))
            if sds_tag_create_list:
                crud.sdsTag.create_bulk(db, list_obj_in=sds_tag_create_list)

        db.commit()
        res = jsonable_encoder({"message": Translator.t('messages.success_message')})
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


class DeleteCompanySdsesBody(BaseModel):
    sds_uuid_list: List[str] = Field(...)
    is_selected_whole_sdses: bool = Field(default=False)
    order_by_created_at: str = Field(default='')
    order_by_revised_at: str = Field(default='')
    order_by_name: str = Field(default='')
    order_by_status: str = Field(default='')
    order_by_assessed_at: str = Field(default='')
    order_by_supplier_confirmed_at: str = Field(default='')
    # filter
    is_selected_whole_sdses: bool = Field(default=False)
    keyword_list: List[str] = Field(default=[])
    status_id_list: List[int] = Field(default=[])
    order_by_created_at: str = Field(default='')
    order_by_revised_at: str = Field(default='')
    order_by_name: str = Field(default='')
    order_by_status: str = Field(default='')
    user_id_list: List[str] = Field(default=[])
    tag_id_list: List[int] = Field(default=[])
    department_id_list: List[str] = Field(default=[])
    dynamic_list_id_list: List[int] = Field(default=[])
    sds_name: str = Field(default='')
    product_name: str = Field(default='')
    revised_at_start_date: Optional[str] = Field(default='')
    revised_at_end_date: Optional[str] = Field(default='')
    created_at_start_date: Optional[str] = Field(default='')
    created_at_end_date: Optional[str] = Field(default='')
    has_product: bool = Field(default=False)
    has_section1: bool = Field(default=False)
    has_section2: bool = Field(default=False)
    has_section3: bool = Field(default=False)
    has_section8: bool = Field(default=False)
    has_section8_acgih: bool = Field(default=False)
    has_section8_jsoh: bool = Field(default=False)
    has_section8_dnel_dmel: bool = Field(default=False)
    has_section9: bool = Field(default=False)
    has_section14: bool = Field(default=False)
    has_section15: bool = Field(default=False)
    has_assistant_log_cannot_analysis: bool = Field(default=False)
    has_assistant_log_reconfirmation: bool = Field(default=False)
    is_latest_only: bool = Field(default=False)

@router.put("/{company_id}/sdses/delete", response_model=DeleteCompanySdsesResponse)
def delete_company_sdses(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_sds_delete_permission),
    body: DeleteCompanySdsesBody,
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        sds_uuid_list(list[str]): 削除するsdsデータのuuidのリスト
    Returns:
        None
    """
    try:
        if not body.is_selected_whole_sdses and not body.sds_uuid_list:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)
        if not body.is_selected_whole_sdses:
            sdses = crud.sds.get_sdses_by_uuid(db=db, uuid_list=body.sds_uuid_list,)
        else:
            status_id_list = body.status_id_list
            if len(status_id_list) == 0:
                status_id_list = StatusId.to_list()
            sdses = crud.sds.get_sdses(
                db,
                company_id=company_id,
                status_id_list=status_id_list,
                user_id_list=body.user_id_list,
                department_id_list=body.department_id_list,
                tag_id_list=body.tag_id_list,
                dynamic_list_id_list=body.dynamic_list_id_list,
                order_by_assessed_at=body.order_by_assessed_at,
                order_by_created_at=body.order_by_created_at,
                order_by_revised_at=body.order_by_revised_at,
                order_by_name=body.order_by_name,
                order_by_status=body.order_by_status,
                order_by_supplier_confirmed_at=body.order_by_supplier_confirmed_at,
                keyword_list=body.keyword_list,
                sds_name=body.sds_name,
                product_name=body.product_name,
                revised_at_start_date=body.revised_at_start_date,
                revised_at_end_date=body.revised_at_end_date,
                created_at_start_date=body.created_at_start_date,
                created_at_end_date=body.created_at_end_date,
                has_product=body.has_product,
                has_section1=body.has_section1,
                has_section2=body.has_section2,
                has_section3=body.has_section3,
                has_section8=body.has_section8,
                has_section8_acgih=body.has_section8_acgih,
                has_section8_jsoh=body.has_section8_jsoh,
                has_section8_dnel_dmel=body.has_section8_dnel_dmel,
                has_section9=body.has_section9,
                has_section14=body.has_section14,
                has_section15=body.has_section15,
                has_assistant_log_cannot_analysis=body.has_assistant_log_cannot_analysis, # noqa E501
                has_assistant_log_reconfirmation=body.has_assistant_log_reconfirmation, # noqa E501
                is_latest_only=body.is_latest_only,
                is_order_by_desc=True,
                limit=None,
            )

        # アルバイトの作業中のSDSが混ざってる場合は削除できないようにする
        denied_sds_list = []
        for sds in sdses:
            if sds.status_id in [
                StatusId.FIRST_CHECK_PROCESSING,
                StatusId.FIRST_CHECK_DONE,
                StatusId.SECOND_CHECK_PROCESSING,
            ]:
                denied_sds_list.append({"uuid": sds.uuid, "name": sds.name})

        if denied_sds_list:
            return JSONResponse(content={
                "detail": Translator.t('messages.data_analysis_deletion_error'),
                "denied_sds_list": denied_sds_list,
            }, status_code=400)

        to_delete_sds_uuid_list = [to_delete_sds.uuid for to_delete_sds in sdses]

        sdses = crud.sds.updateDeletedAtBulk(
            db=db,
            uuid_list=to_delete_sds_uuid_list,
            deleted_at=datetime.datetime.now(),
        )

        db.commit()

        res = jsonable_encoder(sdses)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content=Translator.t('messages.processing_error'), status_code=400)


class UpdateSdsBody(BaseModel):
    name: str = Field(default="")
    department_id_list: List[str] = Field(default=[])
    tag_id_list: List[str] = Field(default=[])
    assignee_user_id_list: List[str] = Field(default=[])
    note: str = Field(default="")
    attachments: List[schemas.sds_attachment.SdsAttachment] = Field(default=[])
    product_codes: List[schemas.sds_product_code.SdsProductCode] = Field(default=[])
    status_id: int = Field(default=0)
    published_at: Optional[datetime.date] = Field(default=None)
    revised_at: Optional[datetime.date] = Field(default=None)
    supplier_confirmed_at: Optional[datetime.date] = Field(default=None)
    assessed_at: Optional[datetime.date] = Field(default=None)
    sds_section14: schemas.sds_section14.SdsSection14Update = Field(default="")
    updated_by: str = Field(default="")
    sds_section8_list: List[schemas.sds_section8.SdsSection8Update] = Field(default=[])
    products: List[schemas.sds_product.SdsProductUpdate] = Field(default=[])


@router.put(
    "/{company_id}/sdses/{sds_id}",
    response_model=UpdateSdsResponse,
)
async def update_sds(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_id: str = "",
    body: UpdateSdsBody,
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_own_department_sds_edit_permission),
) -> Any:
    """
    Args: company_id(str): companyテーブルのuuid。
    Form: sds_list(list[UploadFile]): スキャンするファイルのデータ

    Returns: None

    Note:
        スキャンする前に、現在アップロードしているSDSの件数をカウントして、上限に達していたらエラーを返す。フロントでも制御する予定
        Cloud Storageに読み取るSDSをアップロードする
        Cloud Functionsでスキャン処理をする
    """
    try:
        prev_sds = crud.sds.get_sds(
            db=db,
            uuid=sds_id,
            has_product=True,
            has_section1=True,
            has_section2=True,
            has_section3=True,
            has_section8=True,
            has_section8_acgih=True,
            has_section8_jsoh=True,
            has_section8_dnel_dmel=True,
            has_section9=True,
            has_section14=True,
            has_section15=True,
            has_assistant_log=False,
            has_assistant_log_cross_check=False,
            has_assistant_log_cannot_analysis=False,
            has_sds_type=False,
        )

        if prev_sds is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)

        sds_department_id_list = [d.uuid for d in prev_sds.departments]
        current_user_department_id_list = [d.uuid for d in current_user.departments]
        # 元データとリクエストの部署変更の差分を取得
        diff_list = (list(set(body.department_id_list) - set(sds_department_id_list)) if len(body.department_id_list) >= len(sds_department_id_list)
                     else list(set(sds_department_id_list) - set(body.department_id_list)))
        has_other_department = any(
            [diff not in current_user_department_id_list for diff in diff_list]
        )
        user_permissions = [p.id for p in current_user.role.permissions]
        if has_other_department and not verify_permission([Permission.SDS_EDIT_OTHER_DEPARTMENT], user_permissions):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=Translator.t('messages.unauthorized_role'),
            )

        # 紐づく部署を更新
        department_in_list = [SdsDepartmentCreate(
            sds_id=sds_id,
            department_id=d,
        ) for d in body.department_id_list]
        crud.sds_department.update(db, sds_id=sds_id, list_obj_in=department_in_list)

        # 紐づくタグを更新
        tag_obj_in = [schemas.sds_tag.SdsTagBase(
            company_id=company_id,
            sds_id=sds_id,
            tag_id=t,
        ) for t in body.tag_id_list]
        crud.sdsTag.update_tags(db, company_id=company_id, sds_id=sds_id, obj_in=tag_obj_in)

        # 紐づく担当ユーザーを更新
        sds_assignee_in_list = [SdsAssigneeCreate(
            sds_id=sds_id,
            user_id=u,
        ) for u in body.assignee_user_id_list]
        crud.sds_assignee.update(db, sds_id=sds_id, list_obj_in=sds_assignee_in_list)

        existing_attachments = crud.sds_attachment.get_by_sds_id(db, sds_id=sds_id)
        existing_attachments_uuids = { attachment.uuid for attachment in existing_attachments }

        new_attachment_uuids = { attachment.uuid for attachment in body.attachments }

        to_add = [attachment for attachment in body.attachments if attachment.uuid not in existing_attachments_uuids]
        to_remove = [attachment for attachment in existing_attachments if attachment.uuid not in new_attachment_uuids]

        for item in to_add:
            crud.sds_attachment.create_sds_attachment(db, obj_in=item)

        for item in to_remove:
            crud.sds_attachment.delete(db, uuid=item.uuid)

        existing_product_codes = crud.sds_product_code.get_by_sds_id(db, sds_id=sds_id)
        existing_product_code_uuids = {product_code.uuid for product_code in existing_product_codes}

        new_product_code_uuid = {product_code.uuid for product_code in body.product_codes}

        to_add = [product_code for product_code in body.product_codes if product_code.uuid not in existing_product_code_uuids]
        to_remove = [product_code for product_code in existing_product_codes if product_code.uuid not in new_product_code_uuid]

        for item in to_remove:
            crud.sds_product_code.delete(db, uuid=item.uuid)

        for item in to_add:
            crud.sds_product_code.create_sds_product_code(db, obj_in=item)

        if prev_sds.status_id <= StatusId.SECOND_CHECK_PROCESSING or body.status_id <= StatusId.SECOND_CHECK_PROCESSING:
            crud.sds_section.update_user_managed(
                db=db,
                sds_id=sds_id,
                name=body.name,
                note=body.note,
                assessed_at=body.assessed_at,
                supplier_confirmed_at=body.supplier_confirmed_at
            )
            db.commit()
            return JSONResponse(status_code=200, content=Translator.t('messages.success_message'),)

        crud.sds_section.update_section0(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsUpdate(
                id=prev_sds.id,
                deleted_at=None,
                name=body.name,
                updated_by=body.updated_by,
                published_at=body.published_at,
                revised_at=body.revised_at,
                supplier_confirmed_at=body.supplier_confirmed_at,
                assessed_at=body.assessed_at,
                status_id=body.status_id,
                note=body.note,
                admin_note=prev_sds.admin_note,
                sds_section8_list=[],
                sds_section14=schemas.SdsSection14Update(
                    id=body.sds_section14.id,
                    sds_id=sds_id,
                    un_number=body.sds_section14.un_number,
                ),
                sds_products=[],
            ),
        )

        orm_products = crud.sds_section.update_products(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsProductUpdate(
                    id=product.id,
                    name=product.name,
                    sds_id=sds_id,
                    sds_section15_list=[],
                    sds_section1_importers=[],
                    sds_section1_manufacturers=[],
                    sds_section2_list=[],
                    sds_section2_label=schemas.SdsSection2LabelUpdate(
                        id=product.sds_section2_label.id,
                        sds_id=sds_id,
                        sds_product_id=product.id,
                        bomb=product.sds_section2_label.bomb,
                        fire=product.sds_section2_label.fire,
                        fire_circle=product.sds_section2_label.fire_circle,
                        gas=product.sds_section2_label.gas,
                        toxic=product.sds_section2_label.toxic,
                        corrosion=product.sds_section2_label.corrosion,
                        exclamation=product.sds_section2_label.exclamation,
                        health=product.sds_section2_label.health,
                        environment=product.sds_section2_label.environment,
                        signal_words=product.sds_section2_label.signal_words,
                        deleted_at=product.sds_section2_label.deleted_at,
                    ),
                    sds_section3=schemas.SdsSection3Update(
                        id=product.sds_section3.id,
                        sds_id=sds_id,
                        sds_product_id=product.id,
                        composition_id=product.sds_section3.composition_id,
                        material_list=[],
                    ),
                    sds_section8_jsoh_list=[],
                    sds_section8_dnel_dmel_list=[],
                    sds_section8_acgih_list=[],
                    sds_section9_list=[],
                    deleted_at=product.deleted_at,
                )
                for product in body.products
            ],
        )
        crud.sds_section.update_section1_importers(
            db=db,
            sds_id=sds_id,
            obj_in_importers=[
                schemas.SdsSection1ImporterUpdate(
                    id=importer.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    name=importer.name,
                    address=importer.address,
                    phone=importer.phone,
                    email=importer.email,
                    deleted_at=importer.deleted_at,
                )
                for i, product in enumerate(body.products)
                for importer in product.sds_section1_importers
            ],
        )

        crud.sds_section.update_section1_manufacturers(
            db=db,
            sds_id=sds_id,
            obj_in_manufacturer=[
                schemas.SdsSection1ManufacturerUpdate(
                    id=manufacturer.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    name=manufacturer.name,
                    address=manufacturer.address,
                    phone=manufacturer.phone,
                    email=manufacturer.email,
                    deleted_at=manufacturer.deleted_at,
                )
                for i, product in enumerate(body.products)
                for manufacturer in product.sds_section1_manufacturers
            ],
        )

        # revision_group_uuid implementation
        # crud.sds.update_revision_group_uuid(db=db, sds_uuid=sds_id)

        crud.sds_section.update_section2(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection2Update(
                    id=section2.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    deleted_at=section2.deleted_at,
                    item_id=section2.item_id,
                    category_id=section2.category_id,
                    sds_section2_hazard_list=[
                        schemas.SdsSection2HazardUpdate(
                            id=hazard.id,
                            sds_id=sds_id,
                            sds_section2_id=hazard.sds_section2_id,
                            hazard_id=hazard.hazard_id,
                            deleted_at=hazard.deleted_at,
                        )
                        for hazard in section2.sds_section2_hazard_list
                    ]
                )
                for i, product in enumerate(body.products)
                for j, section2 in enumerate(product.sds_section2_list)
            ],
        )

        crud.sds_section.update_section2_label(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection2LabelUpdate(
                    id=product.sds_section2_label.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    deleted_at=product.sds_section2_label.deleted_at,
                    bomb=product.sds_section2_label.bomb,
                    fire=product.sds_section2_label.fire,
                    fire_circle=product.sds_section2_label.fire_circle,
                    gas=product.sds_section2_label.gas,
                    toxic=product.sds_section2_label.toxic,
                    corrosion=product.sds_section2_label.corrosion,
                    exclamation=product.sds_section2_label.exclamation,
                    health=product.sds_section2_label.health,
                    environment=product.sds_section2_label.environment,
                    signal_words=product.sds_section2_label.signal_words,
                )
                for i, product in enumerate(body.products)
            ],
        )

        crud.sds_section.update_section3(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection3Update(
                    id=product.sds_section3.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    deleted_at=product.sds_section3.deleted_at,
                    composition_id=product.sds_section3.composition_id,
                    material_list=[
                        schemas.SdsSection3MaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            sds_section3_id=material.sds_section3_id,
                            material_name=material.material_name,
                            concentration=material.concentration,
                            encs_number=material.encs_number,
                            ishl_number=material.ishl_number,
                            is_stated=material.is_stated,
                            concentration_inequality_sign=material.concentration_inequality_sign,
                            concentration_unit=material.concentration_unit,
                            concentration_min=material.concentration_min,
                            concentration_max=material.concentration_max,
                            deleted_at=material.deleted_at,
                            cas_list=[
                                schemas.SdsSection3CasUpdate(
                                    id=cas.id,
                                    sds_id=sds_id,
                                    sds_section3_material_id=cas.sds_section3_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in product.sds_section3.material_list
                    ],
                )
                for i, product in enumerate(body.products)
            ]
        )

        crud.sds_section.update_section8(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection8Update(
                    id=section8.id,
                    sds_id=sds_id,
                    skin_protection=section8.skin_protection,
                    deleted_at=section8.deleted_at,
                )
                for section8 in body.sds_section8_list
            ],
        )

        crud.sds_section.update_section8_acgih(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection8ACGIHUpdate(
                    id=section8.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    category_id=section8.category_id,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    deleted_at=section8.deleted_at,
                    material_list=[
                        schemas.SdsSection8ACGIHMaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            material_name=material.material_name,
                            sds_section8_acgih_id=material.sds_section8_acgih_id,
                            deleted_at=material.deleted_at,
                            cas_list=[
                                schemas.SdsSection8ACGIHCasUpdate(
                                    id=cas.id,
                                    sds_id=sds_id,
                                    sds_section8_acgih_material_id=cas.sds_section8_acgih_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section8.material_list
                    ],
                )
                for i, product in enumerate(body.products)
                for section8 in product.sds_section8_acgih_list
            ],
        )

        crud.sds_section.update_section8_jsoh(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection8JSOHUpdate(
                    id=section8.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    category_concentration_id=section8.category_concentration_id,
                    category_dust_id=section8.category_dust_id,
                    category_dust_respirable_id=section8.category_dust_respirable_id,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    deleted_at=section8.deleted_at,
                    material_list=[
                        schemas.SdsSection8JSOHMaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            material_name=material.material_name,
                            sds_section8_jsoh_id=material.sds_section8_jsoh_id,
                            deleted_at=material.deleted_at,
                            cas_list=[
                                schemas.SdsSection8JSOHCasUpdate(
                                    id=cas.id,
                                    sds_id=sds_id,
                                    sds_section8_jsoh_material_id=cas.sds_section8_jsoh_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section8.material_list
                    ],
                )
                for i, product in enumerate(body.products)
                for section8 in product.sds_section8_jsoh_list
            ],
        )

        crud.sds_section.update_section8_dnel_dmel(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection8DNELDMELUpdate(
                    id=section8.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    category_user_id=section8.category_user_id,
                    category_term_id=section8.category_term_id,
                    category_dust_route_id=section8.category_dust_route_id,
                    category_measurement_id=section8.category_measurement_id,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    deleted_at=section8.deleted_at,
                    material_list=[
                        schemas.SdsSection8DNELDMELMaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            sds_section8_dnel_dmel_id=material.sds_section8_dnel_dmel_id,
                            material_name=material.material_name,
                            deleted_at=material.deleted_at,
                            cas_list=[
                                schemas.SdsSection8DNELDMELCasUpdate(
                                    id=cas.id,
                                    sds_id=sds_id,
                                    sds_section8_dnel_dmel_material_id=cas.sds_section8_dnel_dmel_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section8.material_list
                    ],
                )
                for i, product in enumerate(body.products)
                for section8 in product.sds_section8_dnel_dmel_list
            ],
        )

        crud.sds_section.update_section9(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection9Update(
                    id=section9.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    condition=section9.condition,
                    physical_condition=section9.physical_condition,
                    form=section9.form,
                    deleted_at=section9.deleted_at,
                )
                for i, product in enumerate(body.products)
                for section9 in product.sds_section9_list
            ],
        )

        crud.sds_section.update_section9_flash_point(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection9FlashPointUpdate(
                    id=flash_point.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    unit_id=flash_point.unit_id,
                    flash_point_min=flash_point.flash_point_min,
                    flash_point_max=flash_point.flash_point_max,
                    flash_point_inequality_sign=flash_point.flash_point_inequality_sign,
                    measurement_method=flash_point.measurement_method,
                    deleted_at=flash_point.deleted_at,
                )
                for i, product in enumerate(body.products)
                for flash_point in product.sds_section9_flash_point_list
            ],
        )

        crud.sds_section.update_section9_boiling_point(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection9BoilingPointUpdate(
                    id=boiling_point.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    unit_id=boiling_point.unit_id,
                    boiling_point_min=boiling_point.boiling_point_min,
                    boiling_point_max=boiling_point.boiling_point_max,
                    boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,
                    measurement_method=boiling_point.measurement_method,
                    deleted_at=boiling_point.deleted_at,
                )
                for i, product in enumerate(body.products)
                for boiling_point in product.sds_section9_boiling_point_list
            ]
        )

        crud.sds_section.update_section14(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSection14Update(
                id=body.sds_section14.id,
                sds_id=sds_id,
                deleted_at=None,
                un_number=body.sds_section14.un_number,
            ),
        )

        crud.sds_section.update_section15(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection15Update(
                    id=section15.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    law_id=section15.law_id,
                    regulation1_id=section15.regulation1_id,
                    regulation2_id=section15.regulation2_id,
                    regulation3_id=section15.regulation3_id,
                    regulation4_id=section15.regulation4_id,
                    regulation5_id=section15.regulation5_id,
                    applicable=section15.applicable,
                    text=section15.text,
                    deleted_at=section15.deleted_at,
                    material_list=[
                        schemas.SdsSection15MaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            sds_section15_id=material.sds_section15_id,
                            material_name=material.material_name,
                            deleted_at=material.deleted_at,
                            cas_list=[
                                schemas.SdsSection15CasUpdate(
                                    id=cas.id,
                                    sds_id=sds_id,
                                    sds_section15_material_id=cas.sds_section15_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section15.material_list
                    ],
                )
                for i, product in enumerate(body.products)
                for section15 in product.sds_section15_list
            ],
        )

        db.commit()

        sds = crud.sds.get_sds(
            db,
            uuid=sds_id,
            has_product=True,
            has_section1=True,
            has_section2=True,
            has_section3=True,
            has_section8=True,
            has_section8_acgih=True,
            has_section8_jsoh=True,
            has_section8_dnel_dmel=True,
            has_section9=True,
            has_section14=True,
            has_section15=True,
            has_assistant_log=False,
            has_assistant_log_cross_check=False,
            has_assistant_log_cannot_analysis=False,
            has_sds_type=False,
        )

        return JSONResponse(content=jsonable_encoder({"sds": sds}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


class UpdateReconfirmationSdsBody(BaseModel):
    supplier_confirmed_at: Optional[datetime.date] = Field(default=None)
    assessed_at: Optional[datetime.date] = Field(default=None)
    department_id_list: List[str] = Field(default=[])
    tag_id_list: List[int] = Field(default=[])
    assignee_user_id_list: List[str] = Field(default=[])
    note: str = Field(default="")

    @field_validator("note")
    def note_validator(cls, value):
        return escape_html(value)


# 要確認SDSからのSDS更新リクエスト
@router.put("/{company_id}/sdses/{sds_id}/reconfirmation_sds")
def update_reconfirmation_sds(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_id: str = "",
    body: UpdateReconfirmationSdsBody,
    current_user: User = Depends(deps.get_current_active_user),
    _company=Depends(deps.is_company_user),
    _client_ip=Depends(deps.is_whitelist_ip),
    _has_permission=Depends(deps.has_sds_read_permission),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(
            db=db,
            uuid=sds_id,
            has_product=True,
            has_section1=True,
            has_section2=True,
            has_section3=True,
            has_section8=True,
            has_section8_acgih=True,
            has_section8_jsoh=True,
            has_section8_dnel_dmel=True,
            has_section9=True,
            has_section14=True,
            has_section15=True,
            has_assistant_log=False,
            has_assistant_log_cross_check=False,
            has_assistant_log_cannot_analysis=False,
            has_sds_type=False,
        )

        if prev_sds is None:
            return JSONResponse(
                status_code=400,
                content=Translator.t('messages.bad_request'),
            )

        sds_department_id_list = [d.uuid for d in prev_sds.departments]
        current_user_department_id_list = [d.uuid for d in current_user.departments]
        # 元データとリクエストの部署変更の差分を取得
        diff_list = (list(set(body.department_id_list) - set(sds_department_id_list)) if len(body.department_id_list) >= len(sds_department_id_list)
                     else list(set(sds_department_id_list) - set(body.department_id_list)))
        has_other_department = any(
            [diff not in current_user_department_id_list for diff in diff_list]
        )
        user_permissions = [p.id for p in current_user.role.permissions]
        if has_other_department and not verify_permission([Permission.SDS_EDIT_OTHER_DEPARTMENT], user_permissions):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=Translator.T('messages.unauthorized_role'),
            )

        department_in_list = [SdsDepartmentCreate(
            sds_id=sds_id,
            department_id=d,
        ) for d in body.department_id_list]
        crud.sds_department.update(db, sds_id=sds_id, list_obj_in=department_in_list)

        tag_obj_in = [
            schemas.sds_tag.SdsTagBase(
                company_id=company_id,
                sds_id=sds_id,
                tag_id=t,
            )
            for t in body.tag_id_list
        ]
        crud.sdsTag.update_tags(
            db, company_id=company_id, sds_id=sds_id, obj_in=tag_obj_in
        )

        sds_assignee_in_list = [SdsAssigneeCreate(
            sds_id=sds_id,
            user_id=u,
        ) for u in body.assignee_user_id_list]
        crud.sds_assignee.update(db, sds_id=sds_id, list_obj_in=sds_assignee_in_list)

        crud.sds_section.update_user_managed(
            db=db,
            sds_id=sds_id,
            name=prev_sds.name,
            note=body.note,
            assessed_at=body.assessed_at,
            supplier_confirmed_at=body.supplier_confirmed_at
        )
        db.commit()
        return JSONResponse(
            status_code=200,
            content=Translator.t('messages.success_message'),
        )

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
        )


@router.get("/{company_id}/sds/{sds_id}/pdf", response_model=schemas.company.CompanyResponse)
def get_company_sds_pdf(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_sds_read_permission),
) -> Any:
    try:
        # 指定したファイルがDBになければエラー
        sds = crud.sds.get_sds(db, uuid=sds_id,)
        if sds is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)

        filepath = f"sds/{company_id}/{sds.timestamp}.{sds.replaced_name}"

        # Cloud Storageから署名付きURLを取得
        content = crud.crud_storage.get_file(
            filepath=filepath,
            bucket_name=settings.GOOGLE_STORAGE_BUCKET
        )

        res = jsonable_encoder({"data": base64.b64encode(content), })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


@router.get("/{company_id}/sdses/{sds_id}/attachments/{attachment_id}", response_model=schemas.company.CompanyResponse)
def get_company_sds_attachment(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_id: str = "",
    attachment_id: str = "",
    current_user: User = Depends(deps.get_current_active_user),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_sds_download_permission),
) -> Any:
    try:
        sds = crud.sds.get_sds(db, uuid=sds_id)
        if sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        attachment = crud.sds_attachment.get(db, uuid=attachment_id)

        if attachment is None:
            return JSONResponse(status_code=400, content="Bad Request",)


        filepath = f"{company_id}/{sds_id}/{attachment_id}"

        # Cloud Storageから署名付きURLを取得
        content = crud.crud_storage.get_file(
            filepath=filepath,
            bucket_name=settings.GOOGLE_STORAGE_BUCKET_SDS_ATTACHMENT,
        )

        res = jsonable_encoder({"data": base64.b64encode(content), })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request")


@router.get("/{company_id}/sdses", response_model=GetCompanySdsesResponse)
def get_company_sdses(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    keyword_list: List[str] = Query(default=[]),
    status_id_list: List[int] = Query(default=[]),
    order_by_created_at: str = Query(default=''),
    order_by_revised_at: str = Query(default=''),
    order_by_name: str = Query(default=''),
    order_by_status: str = Query(default=''),
    order_by_assessed_at: str = Query(default=''),
    order_by_supplier_confirmed_at: str = Query(default=''),
    user_id_list: List[str] = Query(default=[]),
    tag_id_list: List[int] = Query(default=[]),
    department_id_list: List[str] = Query(default=[]),
    dynamic_list_id_list: List[int] = Query(default=[]),
    limit: int = Query(default=LIMIT),
    page: int = Query(default=0),
    sds_name: str = Query(default=''),
    product_name: str = Query(default=''),
    manufacturer_name: str = Query(default=''),
    product_code: str = Query(default=''),
    revised_at_start_date: str = Query(default=''),
    revised_at_end_date: str = Query(default=''),
    created_at_start_date: str = Query(default=''),
    created_at_end_date: str = Query(default=''),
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
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_sds_read_permission),
) -> Any:
    try:
        if len(status_id_list) == 0:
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
            order_by_name=order_by_name,
            order_by_status=order_by_status,
            order_by_assessed_at=order_by_assessed_at,
            order_by_supplier_confirmed_at=order_by_supplier_confirmed_at,
            limit=limit,
            skip=page * limit,
            keyword_list=keyword_list,
            sds_name=sds_name,
            manufacturer_name=manufacturer_name,
            product_name=product_name,
            product_code=product_code,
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
            has_assistant_log_cannot_analysis=has_assistant_log_cannot_analysis, # noqa E501
            has_assistant_log_reconfirmation=has_assistant_log_reconfirmation, # noqa E501
            is_order_by_desc=True,
            is_latest_only=is_latest_only,
        )

        # 2023-11-08暫定処理追加 レスポンススキーマで管理したい
        for sds in sdses:
            if sds.created_user:
                sds.created_user.hashed_password = ""

            if sds.updated_user:
                sds.updated_user.hashed_password = ""

            sds.revision_status = sds.get_revision_status()

        res = jsonable_encoder({"sdses": sdses})
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


@router.get("/{company_id}/sdses/count", response_model=GetCompanySdsesCount)
def get_company_sdses_count(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    keyword_list: List[str] = Query(default=[]),
    sds_name: str = Query(default=''),
    product_name: str = Query(default=''),
    manufacturer_name: str = Query(default=''),
    product_code: str = Query(default=''),
    revised_at_start_date: str = Query(default=''),
    revised_at_end_date: str = Query(default=''),
    created_at_start_date: str = Query(default=''),
    created_at_end_date: str = Query(default=''),
    status_id_list: List[int] = Query(default=[]),
    user_id_list: List[str] = Query(default=[]),
    tag_id_list: List[int] = Query(default=[]),
    department_id_list: List[str] = Query(default=[]),
    dynamic_list_id_list: List[int] = Query(default=[]),
    is_latest_only: bool = Query(default=False),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_sds_read_permission),
) -> Any:
    try:
        if len(status_id_list) == 0:
            status_id_list = StatusId.to_list()

        count = crud.sds.count_sdses(
            db,
            company_id=company_id,
            sds_name=sds_name,
            product_name=product_name,
            manufacturer_name=manufacturer_name,
            product_code=product_code,
            revised_at_start_date=revised_at_start_date,
            revised_at_end_date=revised_at_end_date,
            created_at_start_date=created_at_start_date,
            created_at_end_date=created_at_end_date,
            status_id_list=status_id_list,
            user_id_list=user_id_list,
            keyword_list=keyword_list,
            department_id_list=department_id_list,
            tag_id_list=tag_id_list,
            dynamic_list_id_list=dynamic_list_id_list,
            is_latest_only=is_latest_only,
        )

        res = jsonable_encoder({"total": count })

        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)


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


@router.get(
    "/{company_id}/sdses/export_operations", response_model=GetCompanyExportOperations
)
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


# TODO: 現状この処理で発生したエラーはユーザに通知されず、ユーザ側は成功したように見えるため、対応が必要
def request_sds_export_api(
    url: str, sds_uuid_list: Optional[List[str]], user_id: str, company_id: str
):
    res = requests.post(
        url,
        headers={"Content-Type": "application/json"},
        json={
            "sds_uuid_list": sds_uuid_list,
            "user_id": user_id,
            "company_id": company_id,
        },
    )
    return res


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
        export_format: (Optional[str]): エクスポート種別
        custom_format_key: (Optional[str]): カスタムエクスポートの判定キー
        character_code (str): エクスポート文字コード
    """
    res = requests.post(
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
        },
    )
    return res


@router.get("/{company_id}/sdses/export")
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
        # 分析完了,編集中,完了のみエクスポート可
        denied_sds_list = []
        for sds in sdses:
            if sds.status_id not in {
                StatusId.SECOND_CHECK_DONE,
            }:
                denied_sds_list.append({"uuid": sds.uuid, "name": sds.name})

        if denied_sds_list:
            return JSONResponse(
                content={
                    "detail": Translator.t('messages.incomplete_analysis_export_error'),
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
                content=Translator.t('messages.bad_request'),
            )

        if export_type == "normal":
            # Excelエクスポート
            if file_format == "Excel":
                background_tasks.add_task(
                    request_sds_export_api,
                    f"{settings.SDS_GOLANG_API}/companies/{company_id}/users/{current_user.uuid}/export",
                    to_export_sds_uuid_list,
                    current_user.uuid,
                    company_id,
                )
            # 通常CSVエクスポート
            elif file_format == "標準CSV":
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
                    current_user.first_name,
                    current_user.last_name,
                    current_user.email,
                    company_id,
                    company.name,
                    PlanId(company.plan_id).to_string(),
                    to_export_sds_uuid_list,
                    export_format,
                    None,
                    character_code,
                )
            # 標準CREATE SIMPLEエクスポート
            elif file_format == "標準CREATE SIMPLE 製品DB CSV":
                if character_code is None:
                    return JSONResponse(
                        status_code=400,
                        content="Character code is required for normal create simple export",
                    )
                background_tasks.add_task(
                    request_create_simple_api,
                    f"{settings.SDS_EXPORT_CREATE_SIMPLE_API}/api/export/normal/create-simple",
                    current_user.first_name,
                    current_user.last_name,
                    current_user.email,
                    company_id,
                    company.name,
                    PlanId(company.plan_id).to_string(),
                    to_export_sds_uuid_list,
                    None,
                    None,
                    character_code,
                )
            else:
                return JSONResponse(
                    status_code=400,
                    content=Translator.t('messages.export_format_required'),
                )
        elif export_type == "custom":
            export_query = crud.company_custom_export_format.get_by_export_format(
                db=db,
                company_id=company_id,
                export_format=export_format,
            )

            # カスタムCSVエクスポート
            if file_format == "カスタムCSV":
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
                    current_user.first_name,
                    current_user.last_name,
                    current_user.email,
                    company_id,
                    company.name,
                    PlanId(company.plan_id).to_string(),
                    to_export_sds_uuid_list,
                    export_format,
                    export_query.custom_format_key,
                    character_code,
                )
            # カスタムCREATE SIMPLEエクスポート
            elif file_format == "カスタムCREATE SIMPLE":
                if character_code is None:
                    return JSONResponse(
                        status_code=400,
                        content="Character code is required for custom create simple export",
                    )
                background_tasks.add_task(
                    request_create_simple_api,
                    f"{settings.SDS_EXPORT_CREATE_SIMPLE_API}/api/export/custom/create-simple",
                    current_user.first_name,
                    current_user.last_name,
                    current_user.email,
                    company_id,
                    company.name,
                    PlanId(company.plan_id).to_string(),
                    to_export_sds_uuid_list,
                    export_format,
                    export_query.custom_format_key,
                    character_code,
                )
            else:
                return JSONResponse(
                    status_code=400,
                    content=Translator.t('invalid_export_type'),
                )
        else:
            return JSONResponse(
                status_code=400,
                content=Translator.t('messages.invalid_export_type'),
            )

        return JSONResponse(status_code=200, content="Success")

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content=Translator.t('messages.bad_request'),
        )


@router.get("/{company_id}/sdses/{sds_id}", response_model=GetCompanySdsResponse)
def get_company_sds(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_id: str = "",
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_sds_read_permission),
) -> Any:
    try:
        sds = crud.sds.get_sds(
            db,
            uuid=sds_id,
            has_product=True,
            has_section1=True,
            has_section2=True,
            has_section3=True,
            has_section8=True,
            has_section8_acgih=True,
            has_section8_jsoh=True,
            has_section8_dnel_dmel=True,
            has_section9=True,
            has_section14=True,
            has_section15=True,
            has_assistant_log=False,
            has_assistant_log_cross_check=True,
            has_assistant_log_cannot_analysis=False,
            has_sds_type=False,
        )
        if sds is None:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)
        # 自分以外の企業のデータを閲覧しようとしたらエラーを出す
        if current_user.company_id != sds.company_id:
            return JSONResponse(status_code=400, content=Translator.t('messages.bad_request'),)
        # 2023-11-08暫定処理追加 レスポンススキーマで管理したい
        if sds.created_user:
            sds.created_user.hashed_password = ""

        if sds.updated_user:
            sds.updated_user.hashed_password = ""

        res = jsonable_encoder({ "sds": sds, })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)

# Download file as CSV
@router.get("/{company_id}/sdses/download/csv")
async def download_company_sdses_csv(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_uuid_list: Optional[List[str]] = Query(default=None),
    is_selected_whole_sdses: bool = Query(default=False),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_own_department_sds_edit_permission),
    status_id_list: Optional[List[int]] = Query(default=[StatusId.SECOND_CHECK_DONE]),
    dynamic_list_id_list: List[int] = Query(default=[]),
    # filter
    keyword_list: List[str] = Query(default=[]),
    order_by_created_at: str = Query(default=""),
    order_by_revised_at: str = Query(default=""),
    order_by_name: str = Query(default=""),
    order_by_status: str = Query(default=""),
    # リスクアセスメント実施日列
    order_by_assessed_at: str = Query(default=""),
    user_id_list: List[str] = Query(default=[]),
    tag_id_list: List[int] = Query(default=[]),
    department_id_list: List[str] = Query(default=[]),
    sds_name: str = Query(default=""),
    product_name: str = Query(default=""),
    manufacturer_name: str = Query(default=""),
    revised_at_start_date: str = Query(default=""),
    revised_at_end_date: str = Query(default=""),
    created_at_start_date: str = Query(default=""),
    created_at_end_date: str = Query(default=""),
    is_latest_only: bool = Query(default=False),
) -> Any:
    try:
        if not status_id_list:
            status_id_list = StatusId.to_list()
        
        if sds_uuid_list and len(sds_uuid_list) and not is_selected_whole_sdses:
            sdses = crud.sds.get_sdses_by_uuid(
                db=db,
                uuid_list=sds_uuid_list,
                with_departments=True,
                with_tags=True,
            )
        else :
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
                keyword_list=keyword_list,
                sds_name=sds_name,
                product_name=product_name,
                manufacturer_name=manufacturer_name,
                revised_at_start_date=revised_at_start_date,
                revised_at_end_date=revised_at_end_date,
                created_at_start_date=created_at_start_date,
                created_at_end_date=created_at_end_date,
                is_latest_only=is_latest_only,
                is_order_by_desc=True,
                limit=None,
            )

        db.refresh(current_user)
        user_permissions = [p.id for p in current_user.role.permissions]
        if verify_permission([Permission.SDS_EDIT_OWN_DEPARTMENT], user_permissions) and not verify_permission([Permission.SDS_EDIT_OTHER_DEPARTMENT], user_permissions):
            user_departments = {dept.uuid for dept in current_user.departments}
            for sds in sdses:
                sds_departments = [d.uuid  for d in sds.departments]
                if len(sds_departments) > 0:
                    if not set(user_departments).intersection(sds_departments):
                        return JSONResponse(status_code=402, content={'detail': Translator.t('messages.sds_department_edit_permison')})

        csv_data = [{
            "ファイルの固有ID": sds.uuid,
            "PDFのファイル名": sds.name,
            "リスクアセスメント実施日": sds.assessed_at,
            "サプライヤーへの確認日": sds.supplier_confirmed_at,
            "担当部署": ",".join(d.name for d in sds.departments),
            "タグ": ",".join(t.name for t in sds.tags),
            "製品コード": ",".join(pc.product_code for pc in sds.product_codes),
        } for sds in sdses]


        content = pandas.DataFrame(csv_data).to_csv(index=False)

        return Response(
            content=content,
            headers={
                "Content-Type": "text/csv",
                "Content-Disposition": 'attachment; filename="sds-data.csv"'},
            media_type="text/csv",
        )

    except HTTPException as e:
        raise e
    except Exception as e:
        db.rollback()
        raise e
        # cloud_logger.log_exception(e)
        raise HTTPException(status_code=400, detail=Translator.t('messages.bad_request'))

# Bulk Edit With CSV File.
@router.patch("/{company_id}/sdses/batch_patch")
async def batch_patch_sdses_csv(
    *,
    background_tasks: BackgroundTasks,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    status_id_list: Optional[List[int]] = Body(default=[StatusId.SECOND_CHECK_DONE]),
    sds_uuid_list: Optional[List[str]] = Body(default=None),
    is_selected_whole_sdses: bool = Body(default=False),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_own_department_sds_edit_permission),
    dynamic_list_id_list: List[int] = Body(default=[]),
    sds_data: str = Body(default=""),
    isApproved: bool = Body(default=False),
    # filter data
    keyword_list: List[str] = Body(default=[]),
    order_by_created_at: str = Body(default=""),
    order_by_revised_at: str = Body(default=""),
    order_by_name: str = Body(default=""),
    order_by_status: str = Body(default=""),
    # リスクアセスメント実施日列
    order_by_assessed_at: str = Body(default=""),
    user_id_list: List[str] = Body(default=[]),
    tag_id_list: List[int] = Body(default=[]),
    department_id_list: List[str] = Body(default=[]),
    sds_name: str = Body(default=""),
    product_name: str = Body(default=""),
    manufacturer_name: str = Body(default=""),
    revised_at_start_date: str = Body(default=""),
    revised_at_end_date: str = Body(default=""),
    created_at_start_date: str = Body(default=""),
    created_at_end_date: str = Body(default=""),
    is_latest_only: bool = Body(default=False),
) -> Any:
    try:
        parsed_data = json.loads(sds_data)

        if not status_id_list:
            status_id_list = StatusId.to_list()

        if sds_uuid_list and len(sds_uuid_list) and not is_selected_whole_sdses:
            sdses = crud.sds.get_sdses_by_uuid(
                db=db,
                uuid_list=sds_uuid_list,
                with_departments=True,
                with_tags=True,
            )
        else :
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
                keyword_list=keyword_list,
                sds_name=sds_name,
                product_name=product_name,
                manufacturer_name=manufacturer_name,
                revised_at_start_date=revised_at_start_date,
                revised_at_end_date=revised_at_end_date,
                created_at_start_date=created_at_start_date,
                created_at_end_date=created_at_end_date,
                is_latest_only=is_latest_only,
                is_order_by_desc=True,
                limit=None,
            )
        
        db.refresh(current_user)   
        user_permissions = [p.id for p in current_user.role.permissions]

        if isApproved:
            background_tasks.add_task(
                process_background_updates,
                db=db,
                company_id=company_id,
                current_user=current_user,
                user_permissions=user_permissions,
                parsed_data=parsed_data,
                sdses=sdses
            )

        return JSONResponse(content="success")

    except HTTPException as e:
        raise e
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        raise HTTPException(status_code=400, detail=Translator.t('messages.bad_request'))

# Update SDS Datas With Uploaded CSV data
def process_sds_updates(db: Session, update_data: dict, company_id: str):
    uuid = update_data['sdsID']
    pdf_name = update_data['pdfName']
    risk_assess_date = update_data['riskAssessDate']
    supplier_confirmation_date = update_data['supplierConfirmationDate']
    department_names = update_data['department'].split(',')
    tag_names = update_data['tag'].split(',')
    product_codes = update_data['productCode'].split(',') or []

    departments: List[Department] = []
    tags: List[Tag] = []

    # Udate PDF Name
    pdf_name_obj_in = SdsUpdateName(name=pdf_name)
    crud.sds.update_sds_name(db=db, sds_id=uuid, obj_in=pdf_name_obj_in)

    # Update the risk_assess_date
    if risk_assess_date is not None:
        risk_assess_date_obj_in = SdsUpdateAssessedDate(assessed_at=parse_date(risk_assess_date))
    else:
        risk_assess_date_obj_in = SdsUpdateAssessedDate(assessed_at=None)
    crud.sds.update_sds_assessed_date(db=db, sds_id=uuid, obj_in=risk_assess_date_obj_in)

    # Update the supplier confirmation date
    if supplier_confirmation_date is not None:
        supplier_confirmation_date_obj_in = SdsUpdateSupplierConfirmedDate(supplier_confirmed_at=parse_date(supplier_confirmation_date))
    else:
        supplier_confirmation_date_obj_in = SdsUpdateSupplierConfirmedDate(supplier_confirmed_at=None)
    crud.sds.update_sds_supplier_confirmed_date(db=db, sds_id=uuid, obj_in=supplier_confirmation_date_obj_in)

    # Update Department
    for m_dept in department_names:
        if m_dept:
            department = crud.department.get_by_name(db=db, name=m_dept, company_id=company_id)
            departments.append(department)
        else:
            crud.sds_department.delete_by_sds_id(db=db, sds_id=uuid)

    department_in_list = [SdsDepartmentCreate(
        sds_id=uuid,
        department_id=d.uuid,
    ) for d in departments]
    crud.sds_department.update(db=db, sds_id=uuid, list_obj_in=department_in_list)

    # Update Tag
    for m_tag in tag_names:
        if m_tag:
            tag = crud.tag.get_by_name(db=db, name=m_tag, company_id=company_id)
            tags.append(tag)
        else:
            crud.sdsTag.delete_tag_by_sid_and_com_id(db=db, company_id=company_id, sds_id=uuid)

    tag_obj_in = [SdsTagCreate(
            company_id=company_id,
            sds_id=uuid,
            tag_id=t.id,
        ) for t in tags]
    crud.sdsTag.update_tags(db=db, company_id=company_id, sds_id=uuid, obj_in=tag_obj_in)

    # Update Productcode
    prod_objs_in = [
        SdsProductCodeCreate(
            uuid=str(uuid_lib.uuid4()),
            sds_id=uuid,
            product_code=product_code.strip(),
        )
        for product_code in product_codes if product_code
    ]
    crud.sds_product_code.update_bulk(db=db, sds_id=uuid, obj_in=prod_objs_in)

# Helper functions for batch patch
def handle_preview(db: Session, parsed_data: list, sdses: list, company_id: str, user_permissions: list, current_user: User):
    response = initialize_preview_response(len(parsed_data))
    
    for item in parsed_data:
        if 'sdsID' not in item:
            response['status_code'] = 422
            response['error']['msg'] = Translator.t('messages.encode_type_invalid')
            return JSONResponse(status_code=422, content=response)

        if 'sdsID' in item and not item['sdsID']:
            response['status_code'] = 422
            response['error']['msg'] = Translator.t('messages.sds_id_is_not_null')
            return JSONResponse(status_code=422, content=response)

        stored_sds_ids = [sds.uuid for sds in sdses]
        if item['sdsID'] not in stored_sds_ids:
            response['status_code'] = 422
            response['error']['msg'] = f"{Translator.t('messages.sds_id_is_not_exist')} {item['PDFのファイル名']}"
            return JSONResponse(status_code=422, content=response)

        try:
            sds = crud.sds.get_sds(db=db, uuid=item['sdsID'])
            validate_update(db, sds, item, response, company_id, user_permissions, current_user)
        except (ValueError, PermissionError) as e:
            handle_validation_errors(response, e)

    return JSONResponse(status_code=response['status_code'], content=response)

def initialize_preview_response(total: int) -> dict:
    return {
        'total_number': total,
        'name_changed_number': 0,
        'risk_assess_date_changed_number': 0,
        'supplier_confirmation_date_changed_number': 0,
        'department_changed_number': 0,
        'tag_changed_number': 0,
        'product_code_changed_number': 0,
        'status_code': 200,
        'error': {'msg': ''}
    }

def validate_update(db: Session, sds: Sds, item: dict, response: dict, company_id: str, user_permissions: list, current_user: User):
    pdf_name = item['pdfName']
    risk_assess_date = item['riskAssessDate']
    supplier_confirmation_date = item['supplierConfirmationDate']
    product_codes = item['productCode'].split(',')
    tags = item['tag'].split(',')
    departments = item['department'].split(',')

    stored_tags = [t.name for t in sds.tags] or ['']
    stored_departments = [d.name for d in sds.departments] or ['']
    stored_product_codes = [p.product_code for p in sds.product_codes] or ['']
    user_departments = [dept.uuid for dept in current_user.departments]

    # pdf_name can't be null and file type only can pdf.
    if not pdf_name or pdf_name.strip() == "":
        raise ValueError(Translator.t('messages.sds_name_is_not_null'))
    if pdf_name.split(".")[-1].lower() != 'pdf':
        raise ValueError(Translator.t('messages.sds_file_is_not_pdf'))
    if pdf_name != sds.name:
        response['name_changed_number'] += 1

    # risk_assess_date type only can YYYY-MM-DD.
    if risk_assess_date and not re.match(r'^\d{4}-\d{2}-\d{2}$', risk_assess_date):
        raise ValueError(Translator.t('messages.sds_risk_assess_date_type'))
    if parse_date(risk_assess_date) != sds.assessed_at:
        response['risk_assess_date_changed_number'] += 1
    
    # supplier_confirmation_date type only can YYYY-MM-DD.
    if supplier_confirmation_date and not re.match(r'^\d{4}-\d{2}-\d{2}$', supplier_confirmation_date):
        raise ValueError(Translator.t('messages.sds_supplier_confirmation_date_type'))
    if parse_date(supplier_confirmation_date) != sds.supplier_confirmed_at:
        response['supplier_confirmation_date_changed_number'] += 1

    # validate departments.
    valid_pass_department_ids = []
    for department in departments:
        if department:
            if re.match(r'^[^a-zA-Z0-9\u3040-\u30FF\u4E00-\u9FFF]', department):
                raise ValueError(Translator.t('messages.sds_department_charator_issue'))
            stored_department = crud.department.get_by_name(db=db, name=department, company_id=company_id)
            if not stored_department:
                raise ValueError(f"{Translator.t('messages.sds_department_non_exist')} {department}")
            valid_pass_department_ids.append(stored_department.uuid)

    if len(valid_pass_department_ids) > 0 and verify_permission([Permission.SDS_EDIT_OWN_DEPARTMENT], user_permissions) and not verify_permission([Permission.SDS_EDIT_OTHER_DEPARTMENT], user_permissions):
        if not set(user_departments).intersection(valid_pass_department_ids):
            raise ValueError(f"{Translator.t('messages.sds_department_non_edit')}")

    # increase the different department count
    posted_departments_set = set(departments)
    stored_departments_set = set(stored_departments)
    if posted_departments_set != stored_departments_set:
        response['department_changed_number'] += 1
    
    # validate tags.
    for tag in tags:
        if tag:
            if len(tag) > 45:
                raise ValueError(Translator.t('messages.sds_tag_name_is_not_over_45'))
            stored_tag = crud.tag.get_by_name(db=db, name=tag, company_id=company_id)
            if not stored_tag:
                raise ValueError(f"{Translator.t('messages.tag_name_invalid')} {tag}")

    # increase the different tag count
    posted_tags_set = set(tags)
    stored_tags_set = set(stored_tags)
    if posted_tags_set != stored_tags_set:
        response['tag_changed_number'] += 1

    # validate prodcode.
    posted_product_code_set = set(product_codes)
    stored_product_code_set = set(stored_product_codes)
    if posted_product_code_set != stored_product_code_set:
        response['product_code_changed_number'] += 1

def handle_validation_errors(response: dict, error: Exception):
    error_type = {
        ValueError: lambda e: 'msg',
        PermissionError: lambda _: 'msg'
    }.get(type(error), lambda _: '')(error)
    
    if error_type:
        response['error'][error_type] = str(error)
        response['status_code'] = 422
    else:
        # Log unexpected errors for debugging
        cloud_logger.warning(f"Unexpected error type: {type(error)}. Error: {str(error)}")

def process_background_updates(db: Session, company_id: str, current_user: User, user_permissions: list, parsed_data: list, sdses: list):
    success_num = 0
    failed_num = 0
    try:
        for item in parsed_data:
            sds = next((s for s in sdses if s.uuid == item['sdsID']), None)
            if not sds:
                # cloud_logger.warning(f"SDS not found for UUID: {item['sdsID']}")
                failed_num += 1
                continue

            try:
                with db.begin_nested():
                    process_sds_updates(db, item, company_id)
                    success_num += 1
                    # cloud_logger.info(f"Successfully updated SDS: {sds.uuid}")
                db.commit()
            except Exception as e:
                db.rollback()
                # cloud_logger.error(f"Failed to update SDS: {sds.uuid}. Error: {str(e)}")
                failed_num += 1
        
        # cloud_logger.info(f"Batch update completed. Success: {success_num}, Failed: {failed_num}")
        send_notification_email(current_user, success_num, failed_num)
    except Exception as e:
        cloud_logger.log_exception(e)
        db.rollback()
        raise

def send_notification_email(current_user: User, success_num: int, failed_num: int):
    email_content = f"""
        {current_user.last_name}様<br/>
        お世話になります。ケミカンです。<br/>
        CSVファイルでのSDS一括編集が完了いたしました。<br/>
        編集に成功したSDSの件数: {success_num}件 <br/>
        編集に失敗したSDSの件数: {failed_num}件 <br/>
        SDS一覧から結果のご確認ができるようになっております。<br/>
        ※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br/>
        送信専用アドレスのため、ご返信いただいてもお返事ができません。<br/>
        あらかじめご了承ください。<br/>
        ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br/>
        =================================== <br/>
        株式会社ケミカン <br/>
        〒104-0045 <br/>
        東京都中央区築地 3-7-1 <br/>
        会社ウェブサイト： https://chemican.net/ <br/>
        ケミカンウェブサイト： https://sdsocr.com/ <br/>
        お問い合わせ： <br/>
        https://chemican.com/ja/contact <br/>
        ===================================
    """
    send_email(
        toList=[current_user.email],
        subject="[ケミカン]CSVファイルでのSDS一括編集が完了いたしました。",
        mime_type="html",
        content=email_content
    )

def perform_sds_deep_copy(db: Session, target_sds: Sds, source_sds: Sds):
    """
    Perform a deep copy of all SDS data from a source SDS to a target SDS.
    
    This function handles copying all associated data including:
    - Products
    - Section 1 data (manufacturers and importers)
    - Section 2 data (hazards and labels)
    - Section 3 data (materials and CAS numbers)
    - Section 8 data (ACGIH, JSOH, DNEL/DMEL)
    - Section 9 data (physical properties, flash point, boiling point)
    - Section 14 data (transport information)
    - Section 15 data (regulatory information)
    - SDS Type data (including language settings)
    
    Args:
        db: Database session
        target_sds: The SDS object to copy data to (destination)
        source_sds: The SDS object to copy data from (source)
    """
    # Deep copy products - we need to get product IDs to relate other sections
    new_products = []
    if source_sds.sds_products:                   
        # Create new products based on matching SDS
        product_list = []
        for product in source_sds.sds_products:
            product_create = SdsProductCreate(
                sds_id=target_sds.uuid,
                name=product.name
            )
            product_list.append(product_create)
        
        new_products = crud.sds_section.create_sds_products(db=db, list_obj_in=product_list)
    
    # Deep copy section1 data (manufacturers and importers)
    # Manufacturers
    manufacturers_list = []
    for i, product in enumerate(source_sds.sds_products):
        if i < len(new_products):
            for manufacturer in product.sds_section1_manufacturers:
                manufacturer_copy = schemas.SdsSection1ManufacturerCreate(
                    sds_id=target_sds.uuid,
                    sds_product_id=new_products[i].id,
                    name=manufacturer.name,
                    address=manufacturer.address,
                    phone=manufacturer.phone,
                    email=manufacturer.email,
                    deleted_at=None
                )
                manufacturers_list.append(manufacturer_copy)
    
    if manufacturers_list:
        db.bulk_insert_mappings(SdsSection1Manufacturer, manufacturers_list)
        db.flush()
    
    # Importers
    importers_list = []
    for i, product in enumerate(source_sds.sds_products):
        if i < len(new_products):
            for importer in product.sds_section1_importers:
                importer_copy = schemas.SdsSection1ImporterCreate(
                    sds_id=target_sds.uuid,
                    sds_product_id=new_products[i].id,
                    name=importer.name,
                    address=importer.address,
                    phone=importer.phone,
                    email=importer.email,
                    deleted_at=None
                )
                importers_list.append(importer_copy)
    
    if importers_list:
        db.bulk_insert_mappings(SdsSection1Importer, importers_list)
        db.flush()
    
    # Deep copy section2 data (hazards, labels)
    section2_list = []
    for i, product in enumerate(source_sds.sds_products):
        if i < len(new_products):
            for section2 in product.sds_section2_list:
                section2_copy = SdsSection2(
                    sds_id=target_sds.uuid,
                    sds_product_id=new_products[i].id,
                    classification=section2.classification,
                    deleted_at=None
                )
                db.add(section2_copy)
                section2_list.append(section2_copy)
    
    if section2_list:
        db.flush()  # Flush to get IDs for the new section2 records
        
        # Copy section2 hazards
        hazard_list = []
        for i, product in enumerate(source_sds.sds_products):
            if i < len(new_products) and i < len(section2_list):
                for s2_idx, section2 in enumerate(product.sds_section2_list):
                    if s2_idx < len(section2_list):
                        for hazard in section2.sds_section2_hazard_list:
                            hazard_copy = SdsSection2Hazard(
                                sds_id=target_sds.uuid,
                                sds_section2_id=section2_list[s2_idx].id,
                                hazard_statement_id=hazard.hazard_statement_id,
                                hazard_class_id=hazard.hazard_class_id,
                                hazard_category_id=hazard.hazard_category_id,
                                deleted_at=None
                            )
                            hazard_list.append(hazard_copy)
        
        if hazard_list:
            db.bulk_insert_mappings(SdsSection2Hazard, hazard_list)
            db.flush()
        
        # Copy section2 labels
        label_list = []
        for i, product in enumerate(source_sds.sds_products):
            if i < len(new_products) and i < len(section2_list):
                for s2_idx, section2 in enumerate(product.sds_section2_list):
                    if s2_idx < len(section2_list):
                        for label in section2.label_list:
                            label_copy = SdsSection2Label(
                                sds_id=target_sds.uuid,
                                sds_section2_id=section2_list[s2_idx].id,
                                signal_word=label.signal_word,
                                pictogram_ids=label.pictogram_ids,
                                precautionary_statement_ids=label.precautionary_statement_ids,
                                deleted_at=None
                            )
                            label_list.append(label_copy)
        
        if label_list:
            db.bulk_insert_mappings(SdsSection2Label, label_list)
            db.flush()
    
    # Deep copy section3 data (materials and CAS numbers)
    section3_list = []
    for i, product in enumerate(source_sds.sds_products):
        if i < len(new_products):
            for section3 in product.sds_section3_list:
                section3_copy = SdsSection3(
                    sds_id=target_sds.uuid,
                    sds_product_id=new_products[i].id,
                    deleted_at=None
                )
                db.add(section3_copy)
                section3_list.append(section3_copy)
    
    if section3_list:
        db.flush()  # Flush to get IDs for the new section3 records
        
        # Copy section3 materials
        material_list = []
        for i, product in enumerate(source_sds.sds_products):
            if i < len(new_products) and i < len(section3_list):
                for s3_idx, section3 in enumerate(product.sds_section3_list):
                    if s3_idx < len(section3_list):
                        for material in section3.material_list:
                            material_copy = SdsSection3Material(
                                sds_id=target_sds.uuid,
                                sds_section3_id=section3_list[s3_idx].id,
                                name=material.name,
                                concentration_min=material.concentration_min,
                                concentration_max=material.concentration_max,
                                concentration_unit=material.concentration_unit,
                                deleted_at=None
                            )
                            material_list.append(material_copy)
        
        if material_list:
            db.bulk_insert_mappings(SdsSection3Material, material_list)
            db.flush()
            
            # Copy section3 CAS numbers
            cas_list = []
            material_idx = 0
            for i, product in enumerate(source_sds.sds_products):
                if i < len(new_products):
                    for section3 in product.sds_section3_list:
                        for material in section3.material_list:
                            if material_idx < len(material_list):
                                for cas in material.cas_list:
                                    cas_copy = SdsSection3Cas(
                                        sds_id=target_sds.uuid,
                                        sds_section3_material_id=material_list[material_idx].id,
                                        cas_number=cas.cas_number,
                                        deleted_at=None
                                    )
                                    cas_list.append(cas_copy)
                            material_idx += 1
            
            if cas_list:
                db.bulk_insert_mappings(SdsSection3Cas, cas_list)
                db.flush()
    
    # Deep copy section8 data (general)
    # Create basic section8 data
    crud.sds_section.create_section8(db=db, sds_id=target_sds.uuid)
    
    # Deep copy section8 ACGIH data
    for i, product in enumerate(source_sds.sds_products):
        if i < len(new_products):
            for section8_acgih in product.sds_section8_acgih_list:
                # Create ACGIH
                new_acgih = crud.sds_section.create_section8_acgih(
                    db=db, 
                    sds_id=target_sds.uuid,
                    sds_product_id=new_products[i].id
                )
                
                # Copy materials and their CAS numbers
                for material in section8_acgih.material_list:
                    new_material = crud.sds_section.create_section8_acgih_material(
                        db=db,
                        sds_id=target_sds.uuid,
                        sds_section8_acgih_id=new_acgih.id
                    )
                    
                    # Copy CAS numbers
                    for cas in material.cas_list:
                        crud.sds_section.create_section8_acgih_cas(
                            db=db,
                            sds_id=target_sds.uuid,
                            sds_section8_acgih_material_id=new_material.id
                        )
    
    # Deep copy section8 JSOH data
    for i, product in enumerate(source_sds.sds_products):
        if i < len(new_products):
            for section8_jsoh in product.sds_section8_jsoh_list:
                # Create JSOH
                new_jsoh = crud.sds_section.create_section8_jsoh(
                    db=db, 
                    sds_id=target_sds.uuid,
                    sds_product_id=new_products[i].id
                )
                
                # Copy materials and their CAS numbers
                for material in section8_jsoh.material_list:
                    new_material = crud.sds_section.create_section8_jsoh_material(
                        db=db,
                        sds_id=target_sds.uuid,
                        sds_section8_jsoh_id=new_jsoh.id
                    )
                    
                    # Copy CAS numbers
                    for cas in material.cas_list:
                        crud.sds_section.create_section8_jsoh_cas(
                            db=db,
                            sds_id=target_sds.uuid,
                            sds_section8_jsoh_material_id=new_material.id
                        )
    
    # Deep copy section8 DNEL/DMEL data
    for i, product in enumerate(source_sds.sds_products):
        if i < len(new_products):
            for section8_dnel_dmel in product.sds_section8_dnel_dmel_list:
                # Create DNEL/DMEL
                new_dnel_dmel = crud.sds_section.create_section8_dnel_dmel(
                    db=db, 
                    sds_id=target_sds.uuid,
                    sds_product_id=new_products[i].id
                )
                
                # Copy materials and their CAS numbers
                for material in section8_dnel_dmel.material_list:
                    new_material = crud.sds_section.create_section8_dnel_dmel_material(
                        db=db,
                        sds_id=target_sds.uuid,
                        sds_section8_dnel_dmel_id=new_dnel_dmel.id
                    )
                    
                    # Copy CAS numbers
                    for cas in material.cas_list:
                        crud.sds_section.create_section8_dnel_dmel_cas(
                            db=db,
                            sds_id=target_sds.uuid,
                            sds_section8_dnel_dmel_material_id=new_material.id
                        )
    
    # Deep copy section9 data (physical and chemical properties)
    section9_list = []
    for i, product in enumerate(source_sds.sds_products):
        if i < len(new_products):
            for section9 in product.sds_section9_list:
                section9_copy = schemas.SdsSection9Create(
                    sds_id=target_sds.uuid,
                    sds_product_id=new_products[i].id,
                    condition=section9.condition,
                    physical_condition=section9.physical_condition,
                    form=section9.form
                )
                section9_list.append(section9_copy)
    
    if section9_list:
        db.bulk_insert_mappings(SdsSection9, section9_list)
        db.flush()
    
    # Copy flash point data
    flash_point_list = []
    for i, product in enumerate(source_sds.sds_products):
        if i < len(new_products):
            for flash_point in product.sds_section9_flash_point_list:
                flash_point_copy = schemas.SdsSection9FlashPointCreate(
                    id=0,
                    sds_id=target_sds.uuid,
                    sds_product_id=new_products[i].id,
                    unit_id=flash_point.unit_id,
                    flash_point_min=flash_point.flash_point_min,
                    flash_point_max=flash_point.flash_point_max,
                    flash_point_inequality_sign=flash_point.flash_point_inequality_sign,
                    measurement_method=flash_point.measurement_method,
                    deleted_at=None
                )
                flash_point_list.append(flash_point_copy)
    
    if flash_point_list:
        db.bulk_insert_mappings(SdsSection9FlashPoint, flash_point_list)
        db.flush()
    
    # Copy boiling point data
    boiling_point_list = []
    for i, product in enumerate(source_sds.sds_products):
        if i < len(new_products):
            for boiling_point in product.sds_section9_boiling_point_list:
                boiling_point_copy = schemas.SdsSection9BoilingPointCreate(
                    id=0,
                    sds_id=target_sds.uuid,
                    sds_product_id=new_products[i].id,
                    unit_id=boiling_point.unit_id,
                    boiling_point_min=boiling_point.boiling_point_min,
                    boiling_point_max=boiling_point.boiling_point_max,
                    boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,
                    measurement_method=boiling_point.measurement_method,
                    deleted_at=None
                )
                boiling_point_list.append(boiling_point_copy)
    
    if boiling_point_list:
        db.bulk_insert_mappings(SdsSection9BoilingPoint, boiling_point_list)
        db.flush()
    
    # Deep copy section14 data (transport information)
    if source_sds.sds_section14:
        # Create section14 with a blank UN number or copy the existing one
        un_number = source_sds.sds_section14.un_number if source_sds.sds_section14.un_number else ""
        section14_copy = SdsSection14(
            sds_id=target_sds.uuid,
            un_number=un_number,
            deleted_at=None
        )
        
        # Remove any existing section14. Since we have a one to one relationship. 
        # Since the copy is done in a new SDS there should not be a section14 already.
        # This is added just in case. Need to make sure this is the correct approach
        db.query(SdsSection14).filter(SdsSection14.sds_id == target_sds.uuid).delete()
        db.flush()
        
        db.add(section14_copy)
        db.flush()
    
    # Deep copy section15 data (regulatory information)
    section15_list = []
    for i, product in enumerate(source_sds.sds_products):
        if i < len(new_products):
            for section15 in product.sds_section15_list:
                section15_copy = schemas.SdsSection15Create(
                    id=0,
                    sds_id=target_sds.uuid,
                    sds_product_id=new_products[i].id,
                    law_id=section15.law_id,
                    regulation1_id=section15.regulation1_id,
                    regulation2_id=section15.regulation2_id,
                    regulation3_id=section15.regulation3_id,
                    regulation4_id=section15.regulation4_id,
                    regulation5_id=section15.regulation5_id,
                    applicable=section15.applicable,
                    text=section15.text
                )
                section15_list.append(section15_copy)
    
    if section15_list:
        db.bulk_insert_mappings(SdsSection15, section15_list)
        db.flush()
        
        # Copy section15 materials
        material_list = []
        for i, product in enumerate(source_sds.sds_products):
            if i < len(new_products):
                for s15_idx, section15 in enumerate(product.sds_section15_list):
                    if s15_idx < len(section15_list):
                        for material in section15.material_list:
                            material_copy = SdsSection15Material(
                                sds_id=target_sds.uuid,
                                sds_section15_id=section15_list[s15_idx].id,
                                name=material.name,
                                deleted_at=None
                            )
                            material_list.append(material_copy)
        
        if material_list:
            db.bulk_insert_mappings(SdsSection15Material, material_list)
            db.flush()
            
            # Copy section15 CAS numbers
            cas_list = []
            material_idx = 0
            for i, product in enumerate(source_sds.sds_products):
                if i < len(new_products):
                    for section15 in product.sds_section15_list:
                        for material in section15.material_list:
                            if material_idx < len(material_list):
                                for cas in material.cas_list:
                                    cas_copy = SdsSection15Cas(
                                        sds_id=target_sds.uuid,
                                        sds_section15_material_id=material_list[material_idx].id,
                                        cas_number=cas.cas_number,
                                        deleted_at=None
                                    )
                                    cas_list.append(cas_copy)
                            material_idx += 1
            
            if cas_list:
                db.bulk_insert_mappings(SdsSection15Cas, cas_list)
                db.flush()
    
    # Copy sds_type if it exists - this includes language settings
    if source_sds.sds_type:
        # Remove any existing type. Since we have a one to one relationship. 
        # Since the copy is done in a new SDS there should not be a type already.
        # This is added just in case. Need to make sure this is the correct approach
        db.query(SdsType).filter(SdsType.sds_id == target_sds.uuid).delete()
        db.flush()
        
        # Create new SDS type with the same language setting
        language_id = source_sds.sds_type.language_id
        # Make sure we use a valid language code (ja-JP or en-US)
        if language_id not in [LanguageId.JA, LanguageId.EN]:
            language_id = LanguageId.JA
            
        sds_type = SdsType(
            sds_id=target_sds.uuid,
            language_id=language_id,
            fee=source_sds.sds_type.fee,
            is_embedded=source_sds.sds_type.is_embedded
        )
        db.add(sds_type)
        db.flush()

def get_hash_matches(db: Session, sds_list: List[schemas.SdsFileWithTag]) -> Dict[str, Sds]:
    """
    Find existing SDS records that match the hash values of the provided SDS list.
    
    Args:
        db: Database session
        sds_list: List of SDS items to check for hash matches
        
    Returns:
        Dict[str, Sds]: A dictionary with sds_uuid as key and matching SDS object as value
    """
    hash_matches = {}
    
    for sds_item in sds_list:
        # Check for hash match if hash_value is provided
        if hasattr(sds_item, 'hash_value') and sds_item.hash_value:
            matching_sds = crud.sds.get_by_hash(db=db, hash_value=sds_item.hash_value)
            if matching_sds:
                hash_matches[sds_item.sds_uuid] = matching_sds
                
    return hash_matches