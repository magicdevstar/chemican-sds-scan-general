import copy
import time
import uuid
from datetime import datetime
from typing import Dict, List, Optional, Any

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud
from app.constant.enum import CompanyFeatureId, PlanId, RoleId, StatusId
from app.core.config import settings
from app.models import Company, CompanyActiveFeature, Department
from app.models.sds_attachment import SdsAttachment
from app.models.tag import Tag
from app.models.sds_product_code import SdsProductCode
from app.models.user import User
from app.schemas import CompanyCreate, DepartmentCreate, DepartmentUserCreate, SdsCreate, SdsSection14Create, \
    WhitelistIpCreate, DynamicListCreate
from app.schemas.sds_department import SdsDepartmentCreate
from app.schemas.user import UserCreate, UserUpdate
from app.schemas.tag import TagCreate
from app.schemas.sds_product_code import SdsProductCodeCreate
from app.schemas.sds_tag import SdsTagCreate
from app.tests.utils.utils import random_email, random_lower_string


def user_authentication_headers(
    *, client: TestClient, email: str, password: str
) -> Dict[str, str]:
    data = {"username": email, "password": password}

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/login/access-token", data=data)
    response = r.json()
    auth_token = response["access_token"]
    headers = {"Authorization": f"Bearer {auth_token}"}
    return headers


def create_random_user(db: Session) -> User:
    email = random_email()
    password = random_lower_string()
    user_id = str(uuid.uuid4())
    user_in = UserCreate(
        uuid=user_id,
        first_name=email,
        last_name=email,
        middle_name=email,
        email=email,
        password=password,
        phone="",
        position="",
    )
    user = crud.user.create(db=db, obj_in=user_in)
    return user


def authentication_token_from_email(
    *, client: TestClient, email: str, db: Session
) -> Dict[str, str]:
    """
    Return a valid token for the user with given email.

    If the user doesn't exist it is created first.
    """
    password = random_lower_string()
    user = crud.user.get_by_email(db, email=email)
    if not user:
        user_in_create = UserCreate(
            uuid="",
            first_name=email,
            last_name=email,
            middle_name=email,
            email=email,
            password=password,
            phone="",
            position="",
        )
        user = crud.user.create(db, obj_in=user_in_create)
    else:
        user_in_update = UserUpdate(password=password)
        user = crud.user.update(db, db_obj=user, obj_in=user_in_update)

    return user_authentication_headers(client=client, email=email, password=password)


def create_company_v2(
    db: Session,
    company_id: Optional[str] = None,
    name: Optional[str] = None,
    phone: Optional[str] = None,
    customer_id: Optional[str] = None,
    subscription_id: Optional[str] = None,
    plan_id: Optional[int] = PlanId.FREE.value,
    next_paid_at: Optional[str] = None,
    renewed_at: Optional[str] = None,
    subscribed_at: Optional[str] = None,
    active_features: Optional[List[str]] = []
) -> Company:
    company = crud.company.create(db=db, obj_in=CompanyCreate(
        uuid=company_id if company_id is not None else str(uuid.uuid4()),
        name=name if name is not None else random_lower_string(),
        phone=phone if phone is not None else random_lower_string(),
        customer_id=customer_id if customer_id is not None else random_lower_string(),
        subscription_id=subscription_id if subscription_id is not None else random_lower_string(),
        plan_id=plan_id,
        next_paid_at=next_paid_at,
        renewed_at=renewed_at,
        subscribed_at=subscribed_at,
    ))
    if active_features:
        list_db_in = [CompanyActiveFeature(
            company_id=company.uuid,
            company_feature_id=feature,
        ) for feature in active_features]
        db.add_all(list_db_in)
        db.flush()
    return copy.deepcopy(crud.company.get(db, uuid=company.uuid))


def create_user_v2(
    client: TestClient,
    db: Session,
    company_id: str,
    user_id: Optional[str] = None,
    email: Optional[str] = None,
    password: Optional[str] = None,
    first_name: Optional[str] = None,
    last_name: Optional[str] = None,
    middle_name: Optional[str] = None,
    position: Optional[str] = "",
    departments: Optional[List[Department]] = [],
    phone: Optional[str] = "",
    role_id: Optional[int] = RoleId.USER_VIEWER.value,
    is_active: Optional[bool] = True
):
    user_uuid = user_id if user_id is not None else str(uuid.uuid4())
    user_password = password if password is not None else 'Passw0rd!'
    crud.user.create(db=db, obj_in=UserCreate(
        company_id=company_id,
        uuid=user_uuid,
        email=email if email is not None else random_email(),
        password=user_password,
        first_name=first_name if first_name is not None else random_lower_string(),
        last_name=last_name if last_name is not None else random_lower_string(),
        middle_name=middle_name if middle_name is not None else random_lower_string(),
        position=position,
        phone=phone,
        role_id=role_id,
        is_active=is_active,
    ))

    if departments:
        for department in departments:
            crud.department_user.create(db=db, obj_in=DepartmentUserCreate(
                user_id=user_uuid,
                department_id=department.uuid,
            ))

    user = crud.user.get(db, uuid=user_uuid)
    if user is None:
        raise ValueError(f"Failed to create user with uuid: {user_uuid}")
    copied_user = copy.deepcopy(user)
    token_headers = user_authentication_headers(
        client=client, email=user.email, password=user_password)
    return {"user": copied_user, "token_headers": token_headers}


def create_department_v2(
    db: Session,
    department_id: Optional[str] = None,
    company_id: Optional[str] = None,
    name: Optional[str] = None
) -> Department:
    department = crud.department.create(db=db, obj_in=DepartmentCreate(
        uuid=department_id if department_id is not None else str(uuid.uuid4()),
        company_id=company_id if company_id is not None else random_lower_string(),
        name=name if name is not None else random_lower_string(),
    ))
    return copy.deepcopy(crud.department.get(db, uuid=department.uuid))


def create_sds_v2(
    db: Session,
    company: Company,
    user: User,
    departments: Optional[List[Department]] = [],
    tags: Optional[List[Tag]] = [],
    product_codes: Optional[List[SdsProductCode]] = [],
    attachments: Optional[List[SdsAttachment]] = [],
    sds_id: Optional[str] = None,
    name: Optional[str] = None,
    replaced_name: Optional[str] = None,
    timestamp: Optional[int] = None,
    published_at: Optional[datetime.date] = None,
    revised_at: Optional[datetime.date] = None,
    deleted_at: Optional[datetime.date] = None,
    note: Optional[str] = None,
    admin_note: Optional[str] = None,
    assessed_at: Optional[datetime.date] = None,
    supplier_confirmed_at: Optional[datetime.date] = None,
    status_id: Optional[int] = StatusId.ASSORT,
    hash_value: Optional[str] = None,
    is_empty_department: bool = False
):
    sds_uuid = sds_id if sds_id is not None else str(uuid.uuid4())
    sds = crud.sds.create(db=db, obj_in=SdsCreate(
        uuid=sds_uuid,
        company_id=company.uuid,
        name=name if name is not None else random_lower_string(),
        replaced_name=replaced_name if replaced_name is not None else random_lower_string(),
        timestamp=timestamp if timestamp is not None else int(time.time()),
        created_by=user.uuid,
        updated_by=user.uuid,
        published_at=published_at,
        deleted_at=deleted_at,
        revised_at=revised_at,
        status_id=status_id,
        assessed_at=assessed_at,
        supplier_confirmed_at=supplier_confirmed_at,
        note=note if note is not None else random_lower_string(),
        admin_note=admin_note if admin_note is not None else random_lower_string(),
        hash_value=hash_value,
        sds_products=[],
        sds_section8_list=[],
        sds_section14=SdsSection14Create(
            un_number="0",
            sds_id=sds_uuid,
        ),
        sds_type=None,
    ))

    if departments:
        for department in departments:
            crud.sds_department.create(db=db, obj_in=SdsDepartmentCreate(
                sds_id=sds.uuid,
                department_id=department.uuid,
            ))
    if tags:
        for tag in tags:
            crud.sdsTag.create(db=db, obj_in=SdsTagCreate(
                sds_id=sds.uuid,
                tag_id=tag.id,
                company_id=tag.company_id,
            ))
    if product_codes:
        for product_code in product_codes:
            crud.sds_product_code.create_sds_product_code(db=db, obj_in=SdsProductCodeCreate(
                sds_id=sds.uuid,
                company_id=tag.company_id,
                product_code=product_code.product_code,
                uuid=product_code.uuid,
            ))
    if attachments:
        for attachment in attachments:
            crud.sds_attachment.create_sds_attachment(db=db, obj_in=SdsAttachment(
                uuid=attachment.uuid,
                sds_id=sds.uuid,
                name=attachment.name,
                mime_type=attachment.mime_type,
            ))
    db.commit()

    return copy.deepcopy(crud.sds.get_sds(
        db,
        uuid=sds.uuid,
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
        has_assistant_log=True,
        has_assistant_log_cross_check=True,
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    ))


def create_whitelist_ip_v2(
    db: Session,
    company: Company,
    ip_address: Optional[str] = None,
    name: Optional[str] = None
):
    ip = ip_address if ip_address else "127.0.0.1"
    crud.whitelist_ip.create(db=db, obj_in=WhitelistIpCreate(
        company_id=company.uuid,
        ip_address=ip,
        name=name if name else random_lower_string(),
    ))
    db.commit()
    whitelist_ip = crud.whitelist_ip.get_by_company_id_and_ip_address(
        db, company_id=company.uuid, ip_address=ip)
    return copy.deepcopy(whitelist_ip)

def create_tag_v2(
    db: Session,
    company_id: str,
    name: Optional[str] = None,
    color: Optional[int] = None
):
    tag = crud.tag.create(db=db, obj_in=TagCreate(
        company_id=company_id,
        name=name if name else random_lower_string(),
        color=color if color else 0,
    ))
    db.commit()

    db.refresh(tag)
    db.expunge(tag)

    return tag


def create_dynamic_list_v2(
    db: Session,
    company_id: str,
    created_by: str,
    name: Optional[str] = None,
    description: Optional[str] = None,
    query: Optional[str] = None,
    is_query_ready: Optional[bool] = True,
    suspended_at: Optional[datetime] = None,
    highlight: Optional[Dict[str, Any]] = {},
    last_count: Optional[int] = 0,
    dbt_types: Optional[List[str]] = None,
    law_ids: Optional[List[int]] = None,
    regulation_ids: Optional[List[int]] = None
):
    dynamic_list = crud.dynamic_list.create(db=db, obj_in=DynamicListCreate(
        name=name if name else random_lower_string(),
        description=description if description else random_lower_string(),
        created_by=created_by,
        query=query,
        is_query_ready=is_query_ready,
        suspended_at=suspended_at,
        highlight=highlight,
        company_id=company_id,
        last_count=last_count,
        dbt_types=dbt_types,
        law_ids=law_ids,
        regulation_ids=regulation_ids,
    ))
    db.commit()
    db.refresh(dynamic_list)
    db.expunge(dynamic_list)
    return dynamic_list
