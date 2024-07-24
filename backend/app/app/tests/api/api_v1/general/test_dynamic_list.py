import uuid
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

import pytest
from app import crud, schemas
from app.constant.constant import ACCESS_TOKEN_EXPIRE_MINUTES
from app.constant.enum import PlanId, RoleId
from app.core.config import settings
from app.core.security import generate_jwt_token
from app.tests.utils.company import create_company_v2, create_user_v2
from app.tests.utils.dynamic_list import create_dynamic_list_v2
from app.tests.utils.utils import random_email
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_get_dynamic_lists_success_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    normal_user_token_headers,
    create_dynamic_lists,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_lists?company_id={create_admin_company.uuid}&limit=50&page=0",  # noqa
        headers=normal_user_token_headers,
    )
    assert r.status_code == 200
    assert r.json()["total"] == 1
    assert r.json()["items"][0]["id"] == create_dynamic_lists.id


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_get_dynamic_lists_detail_success_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    normal_user_token_headers,
    create_dynamic_lists,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_lists/{create_dynamic_lists.id}",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200
    assert r.json()["name"] == create_dynamic_lists.name
    assert r.json()["description"] == create_dynamic_lists.description
    assert r.json()["created_by"] == create_dynamic_lists.created_by


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_request_dynamic_list(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    role_id,
    expected_status,
    teardown,
    db,
    mocker,
) -> None:
    # hubspotのmock
    mocker.patch(
        "app.api.api_v1.endpoints.general.dynamic_list.api_search_contact_by_email",
        return_value=SimpleNamespace(
            total=1,
            results=[SimpleNamespace(
                id="000000",
                properties=dict(
                    hs_lead_status="000000",
                ),
            )]
        ),
    )
    company_uuid = str(uuid.uuid4())
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=company_uuid,
        next_paid_at=None,
        plan_id=PlanId.PAID_UNLIMITED,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841

    user_email = random_email()
    user_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=user_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=user_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=company_uuid,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    department_id = str(uuid.uuid4())
    obj_in_department = schemas.DepartmentCreate(
        uuid=department_id,
        name="開発部門",
        company_id=company_uuid,
    )
    crud.department.create(db, obj_in=obj_in_department)

    obj_in_department_user = schemas.DepartmentUserCreate(
        department_id=department_id,
        user_id=user_uuid,
    )
    crud.department_user.create(db, obj_in=obj_in_department_user)

    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    body = dict(
        company_name="株式会社ケミカン",
        description="作って欲しいです",
        law_regulation_text=[]
    )
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_lists/request",  # noqa
        headers={"Authorization": f"Bearer {access_token}"},
        json=body,
    )

    assert r.status_code == expected_status


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_resume_dynamic_list(
    client: TestClient,
    teardown_before_test,
    role_id,
    expected_status,
    teardown,
    db: Session,
) -> None:
    company = create_company_v2(db=db)
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id,
    )
    dynamic_list = create_dynamic_list_v2(db=db, company=company, created_user=user_info["user"], suspended_at=datetime.now())

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_lists/resume",
        headers=user_info["token_headers"],
        json=dict(
            dynamic_list_ids=[dynamic_list.id],
        )
    )
    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        dynamic_list_after = crud.dynamic_list.get_by_id(db, id=dynamic_list.id)
        assert dynamic_list_after.suspended_at is None


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_suspend_dynamic_list(
    client: TestClient,
    teardown_before_test,
    role_id,
    expected_status,
    teardown,
    db: Session,
) -> None:
    company = create_company_v2(db=db)
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id,
    )
    dynamic_list = create_dynamic_list_v2(db=db, company=company, created_user=user_info["user"], suspended_at=None)

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_lists/suspend",
        headers=user_info["token_headers"],
        json=dict(
            dynamic_list_ids=[dynamic_list.id],
        )
    )
    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        dynamic_list_after = crud.dynamic_list.get_by_id(db, id=dynamic_list.id)
        assert dynamic_list_after.suspended_at is not None
