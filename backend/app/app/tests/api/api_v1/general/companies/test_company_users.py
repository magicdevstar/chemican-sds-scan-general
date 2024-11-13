import re
import uuid
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

import pandas
import pytest
from app import crud, schemas
from app.constant.constant import ACCESS_TOKEN_EXPIRE_MINUTES
from app.constant.enum import (PlanId, RoleId)
from app.core.config import settings
from app.core.security import generate_jwt_token
from app.tests.constant.regex import pattern_uuid
from app.tests.constant.seed import (customer_company_other_user_email,
                                     customer_company_other_user_name,
                                     customer_company_other_user_phone,
                                     customer_company_other_user_position)
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from fastapi import status
from app.tests.utils.utils import random_email
from app.tests.utils.company import create_company_v2, create_department_v2, create_user_v2


def test_get_company_user_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/users",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200

    for user in response:
        assert re.search(pattern_uuid, user["company_id"]) is not None
        assert user["email"] == create_user.email
        assert user["first_name"] == create_user.first_name
        assert user["last_name"] == create_user.last_name
        assert user["middle_name"] == create_user.middle_name
        assert user["deleted_at"] is None
        assert user["is_active"] is True
        assert user["role_id"] == RoleId.USER_ADMIN
        assert user["phone"] == create_user.phone
        assert user["position"] == create_user.position


def test_get_company_user_fail_request_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_subscribed_free_other_company,
    create_other_company_user,
    normal_user_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_other_company.uuid}/users",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_delete_company_user_success(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
) -> None:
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

    user1_email = random_email()
    user1_uuid = str(uuid.uuid4())
    user1_in = schemas.UserCreate(
        uuid=user1_uuid,
        first_name="test",
        last_name="test",
        middle_name="",
        email=user1_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=company_uuid,
        role_id=role_id,
        phone="+819012345678",
        position="",
        is_active=True,
    )
    crud.user.create(db, obj_in=user1_in)  # noqa: F841

    user2_email = random_email()
    user2_uuid = str(uuid.uuid4())
    user2_in = schemas.UserCreate(
        uuid=user2_uuid,
        first_name="test",
        last_name="test",
        middle_name="",
        email=user2_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=company_uuid,
        role_id=RoleId.USER_VIEWER,
        phone="+819012345678",
        position="",
        is_active=True,
    )
    crud.user.create(db, obj_in=user2_in)  # noqa: F841

    db.commit()

    access_token = generate_jwt_token(
        uuid=user1_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/users/{user2_email}",  # noqa
        headers={"Authorization": f"Bearer {access_token}"},
    )

    response = r.json()

    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        assert response["deleted_at"] is not None


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["creator_role_id", "created_user_role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, RoleId.USER_EDITOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, RoleId.USER_VIEWER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_VIEWER, RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_create_company_user(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
    creator_role_id,
    created_user_role_id,
    expected_status,
    mocker,
) -> None:
    # hubspotのmock
    mocker.patch(
        "app.api.api_v1.endpoints.general.companies.users.api_search_contact_by_email",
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
    mocker.patch(
        "app.api.api_v1.endpoints.general.companies.users.create_new_contact",
        return_value=SimpleNamespace(
            id="000000",
        ),
    )
    mocker.patch(
        "app.api.api_v1.endpoints.general.companies.users.api_update_contact_status",
        return_value=SimpleNamespace(
            id="000000",
        ),
    )
    mocker.patch(
        "app.api.api_v1.endpoints.general.companies.users.api_update_contact_properties",
        return_value=SimpleNamespace(
            id="000000",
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
        first_name="test",
        last_name="test",
        middle_name="",
        email=user_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=company_uuid,
        role_id=creator_role_id,
        phone="+81311111111",
        position="",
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
    data = {
        "first_name": customer_company_other_user_name,
        "last_name": customer_company_other_user_name,
        "middle_name": customer_company_other_user_name,
        "email": customer_company_other_user_email,
        "phone": customer_company_other_user_phone,
        "position": customer_company_other_user_position,
        "departments": [department_id],
        "role_id": created_user_role_id,
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/users",  # noqa
        headers={"Authorization": f"Bearer {access_token}"},
        json=data,
    )
    user = r.json()

    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        assert re.search(pattern_uuid, user["company_id"]) is not None
        assert user["email"] == customer_company_other_user_email
        assert user["first_name"] == customer_company_other_user_name
        assert user["last_name"] == customer_company_other_user_name
        assert user["middle_name"] == customer_company_other_user_name
        assert user["deleted_at"] is None
        assert user["is_active"] is False
        assert user["phone"] == customer_company_other_user_phone
        assert user["position"] == customer_company_other_user_position
        for department in user["departments"]:
            assert department["uuid"] == department_id
            assert department["name"] == "開発部門"


@pytest.mark.parametrize(
    ["first_name", "last_name", "middle_name", "email", "phone", "position"],
    [
        pytest.param("", "last_name", "middle_name", "email@example.com", "+819012345678", "position", id="first_name is empty"),
        pytest.param("first,name", "last_name", "middle_name", "email@example.com", "+819012345678", "position", id="first_name has comma"),
        pytest.param("first_name", "", "middle_name", "email@example.com", "+819012345678", "position", id="last_name is empty"),
        pytest.param("first_name", "last,name", "middle_name", "email@example.com", "+819012345678", "position", id="last_name has comma"),
        pytest.param("first_name", "last_name", "middle,name", "email@example.com", "+819012345678", "position", id="middle_name has comma"),
        pytest.param("first_name", "last_name", "middle_name", "", "+819012345678", "position", id="email is empty"),
        pytest.param("first_name", "last_name", "middle_name", "email", "+819012345678", "position", id="email is invalid"),
        pytest.param("first_name", "last_name", "middle_name", "email@example.com", "aaa", "position", id="phone is invalid"),
        pytest.param("first_name", "last_name", "middle_name", "email@example.com", "+819012345678", "~aaa", id="position is invalid"),
    ],
)
def test_create_company_user_validation_fail(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    first_name,
    last_name,
    middle_name,
    email,
    phone,
    position,
):
    company = create_company_v2(db=db)
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=RoleId.USER_ADMIN,
    )

    data = {
        "first_name": first_name,
        "last_name": last_name,
        "middle_name": middle_name,
        "email": email,
        "phone": phone,
        "position": position,
        "departments": [],
        "role_id": RoleId.USER_VIEWER,
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users",  # noqa
        headers=user_info["token_headers"],
        json=data,
    )
    assert r.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_create_company_user_fail_when_other_company_user_try(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    data = {
        "first_name": customer_company_other_user_name,
        "last_name": customer_company_other_user_name,
        "middle_name": customer_company_other_user_name,
        "email": customer_company_other_user_email,
        "password": "password",
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/users",  # noqa
        headers=other_company_user_token_headers,
        json=data,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["updater_role_id", "updated_user_role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, RoleId.USER_EDITOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, RoleId.USER_VIEWER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_VIEWER, RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_update_company_user(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
    updater_role_id,
    updated_user_role_id,
    expected_status,
    mocker,
) -> None:
    company_uuid = str(uuid.uuid4())
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="+81311111111",
        uuid=company_uuid,
        next_paid_at=None,
        plan_id=PlanId.PAID_UNLIMITED,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841

    department_uuid = str(uuid.uuid4())
    crud.department.create(db, obj_in=schemas.DepartmentCreate(
        uuid=department_uuid,
        company_id=company_uuid,
        name="test部"
    ))

    user1_email = random_email()
    user1_uuid = str(uuid.uuid4())
    user1_in = schemas.UserCreate(
        uuid=user1_uuid,
        first_name="test",
        last_name="test",
        middle_name="",
        email=user1_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=company_uuid,
        role_id=updater_role_id,
        phone="+81311111111",
        position="",
        is_active=True,
    )
    crud.user.create(db, obj_in=user1_in)  # noqa: F841

    user2_email = random_email()
    user2_uuid = str(uuid.uuid4())
    user2_in = schemas.UserCreate(
        uuid=user2_uuid,
        first_name="test",
        last_name="test",
        middle_name="",
        email=user2_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=company_uuid,
        role_id=RoleId.USER_VIEWER,
        phone="+81311111111",
        position="",
        is_active=True,
    )
    crud.user.create(db, obj_in=user2_in)  # noqa: F841

    db.commit()

    access_token = generate_jwt_token(
        uuid=user1_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    data = dict(
        first_name="太郎",
        last_name="テスト",
        middle_name="ミドル",
        position="ポジション",
        phone="+819012345678",
        role_id=updated_user_role_id,
        department_id_list=[department_uuid]
    )

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/users/{user2_uuid}",  # noqa
        headers={"Authorization": f"Bearer {access_token}"},
        json=data,
    )
    user = r.json()

    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        assert user["first_name"] == data["first_name"]
        assert user["last_name"] == data["last_name"]
        assert user["middle_name"] == data["middle_name"]
        assert user["phone"] == data["phone"]
        assert user["position"] == data["position"]
        assert user["role_id"] == updated_user_role_id
        assert user["departments"][0]["name"] == "test部"


@pytest.mark.parametrize(
    ["first_name", "last_name", "middle_name", "phone", "position"],
    [
        pytest.param("", "last_name", "middle_name", "+819012345678", "position", id="first_name is empty"),
        pytest.param("first,name", "last_name", "middle_name", "+819012345678", "position", id="first_name has comma"),
        pytest.param("first_name", "", "middle_name", "+819012345678", "position", id="last_name is empty"),
        pytest.param("first_name", "last,name", "middle_name", "+819012345678", "position", id="last_name has comma"),
        pytest.param("first_name", "last_name", "middle,name", "+819012345678", "position", id="middle_name has comma"),
        pytest.param("first_name", "last_name", "middle_name", "aaa", "position", id="phone is invalid"),
        pytest.param("first_name", "last_name", "middle_name", "+819012345678", "~aaa", id="position is invalid"),
    ],
)
def test_update_company_user_validation_fail(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    first_name,
    last_name,
    middle_name,
    phone,
    position,
):
    company = create_company_v2(db=db)
    user_admin = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=RoleId.USER_ADMIN,
    )
    user_viewer = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=RoleId.USER_VIEWER,
    )

    data = {
        "first_name": first_name,
        "last_name": last_name,
        "middle_name": middle_name,
        "phone": phone,
        "position": position,
        "departments": [],
        "role_id": RoleId.USER_VIEWER,
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users/{user_viewer['user'].uuid}",  # noqa
        headers=user_admin["token_headers"],
        json=data,
    )
    assert r.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_update_user_failure_by_change_own_role(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
):
    company = create_company_v2(db=db)
    user_admin = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=RoleId.USER_ADMIN,
    )
    data = {
        "first_name": user_admin["user"].first_name,
        "last_name": user_admin["user"].last_name,
        "middle_name": user_admin["user"].middle_name,
        "phone": user_admin["user"].phone,
        "position": user_admin["user"].position,
        "departments": [],
        "role_id": RoleId.USER_VIEWER,
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users/{user_admin['user'].uuid}",
        headers=user_admin["token_headers"],
        json=data,
    )
    assert r.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_get_company_user_csv(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    role_id,
    expected_status
):
    company = create_company_v2(db=db)
    user = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id,
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users/csv/download",
        headers=user["token_headers"],
    )
    assert r.status_code == expected_status


@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_post_company_user_csv(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    mock_slack_notification,
    mock_send_email,
    role_id,
    expected_status
):
    company = create_company_v2(db=db)
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id,
    )
    department = create_department_v2(db=db, company_id=company.uuid)

    other_user = create_user_v2(
        db=db,
        client=client,
        email="other_user@example.com",
        company_id=company.uuid,
        role_id=RoleId.USER_VIEWER,
    )
    db.commit()

    user = user_info["user"]
    csv_data = pandas.DataFrame({
        "email": [user.email, "example@example.com", other_user["user"].email],
        "last_name": [user.last_name, "last_name", "last_name"],
        "first_name": [user.first_name, "first_name", "first_name"],
        "middle_name": [user.middle_name, "middle_name", "middle_name"],
        "departments": ["", "", department.name],
        "position": ["", "", "position"],
        "phone": [user.phone, "+819012345678", "+819012345678"],
        "role": [role_id.to_name(), RoleId.USER_VIEWER.to_name(), RoleId.USER_VIEWER.to_name()],
        "is_new": ["", "新規", ""],
    }).to_csv(header=["email", "last_name", "first_name", "middle_name", "departments", "position", "phone", "role", "is_new"])
    files = {'file': ('test.csv', csv_data, 'text/csv')}

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users/csv/upload",
        headers=user_info["token_headers"],
        files=files,
    )
    assert r.status_code == expected_status
