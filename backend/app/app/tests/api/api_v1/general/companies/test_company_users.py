import re
import uuid
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

import pandas
import pytest

from app import crud
from app.constant.enum import (CompanyFeatureId, PlanId, RoleId)
from app.core.config import settings
from app.models import UserSearchCriteria
from app.schemas.user_search_criteria import UserSearchCriteriaCreate
from app.tests.constant.regex import pattern_uuid
from app.tests.constant.seed import (customer_company_other_user_email,
                                     customer_company_other_user_name,
                                     customer_company_other_user_phone,
                                     customer_company_other_user_position,
                                     customer_company_other_user_is_subscribe)
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from fastapi import status
from app.tests.utils.company import create_company_v2, create_department_v2, create_user_v2, create_tag_v2, \
    create_dynamic_list_v2


def test_get_company_user_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
    mocker,
) -> None:
    mocker.patch('app.core.auth.get_clerk_users_by_uuid',
                 return_value=[])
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
    create_company,
    create_user,
    mocker,
) -> None:
    mocker.patch('app.core.auth.delete_clerk_user',
                 return_value={'object': 'user', 'id': create_user.uuid, 'deleted': True})
    company = create_company_v2(db=db, plan_id=PlanId.PAID_UNLIMITED)
    user1_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id,
    )

    user2_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=RoleId.USER_VIEWER,
    )

    db.commit()

    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users/{user2_info['user'].email}",  # noqa
        headers=user1_info["token_headers"],
    )

    response = r.json()

    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        assert response["deleted_at"] is not None


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["creator_role_id", "created_user_role_id", "expected_status"],
    [
        pytest.param(RoleId.USER_ADMIN, RoleId.USER_ADMIN,
                     status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_ADMIN, RoleId.USER_EDITOR,
                     status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_ADMIN, RoleId.USER_VIEWER,
                     status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_ADMIN, RoleId.USER_DOWNLOADABLE_VIEWER,
                     status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_ADMIN,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_EDITOR,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_VIEWER,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_ADMIN,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_EDITOR,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_VIEWER,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_DOWNLOADABLE_VIEWER,
                     status.HTTP_403_FORBIDDEN, id="fail"),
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
    mocker.patch('app.core.auth.create_clerk_user',
                 return_value={'status': 'success'})

    company = create_company_v2(db=db, plan_id=PlanId.PAID_UNLIMITED, active_features=[
                                CompanyFeatureId.MANAGE_USER_PERMISSION.value])
    department = create_department_v2(
        db=db, company_id=company.uuid, name="開発部門")
    user = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        departments=[department],
        role_id=creator_role_id,
    )
    db.commit()

    data = {
        "first_name": customer_company_other_user_name,
        "last_name": customer_company_other_user_name,
        "middle_name": customer_company_other_user_name,
        "email": customer_company_other_user_email,
        "phone": customer_company_other_user_phone,
        "position": customer_company_other_user_position,
        "departments": [department.uuid],
        "role_id": created_user_role_id,
        "is_subscribe": customer_company_other_user_is_subscribe,
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users",  # noqa
        headers=user["token_headers"],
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
        for d in user["departments"]:
            assert d["uuid"] == department.uuid
            assert d["name"] == "開発部門"
        assert user["is_subscribe"] == customer_company_other_user_is_subscribe


@pytest.mark.parametrize(
    ["first_name", "last_name", "middle_name", "email", "phone", "position"],
    [
        pytest.param("", "last_name", "middle_name", "email@example.com",
                     "+819012345678", "position", id="first_name is empty"),
        pytest.param("first,name", "last_name", "middle_name", "email@example.com",
                     "+819012345678", "position", id="first_name has comma"),
        pytest.param("first_name", "", "middle_name", "email@example.com",
                     "+819012345678", "position", id="last_name is empty"),
        pytest.param("first_name", "last,name", "middle_name", "email@example.com",
                     "+819012345678", "position", id="last_name has comma"),
        pytest.param("first_name", "last_name", "middle,name", "email@example.com",
                     "+819012345678", "position", id="middle_name has comma"),
        pytest.param("first_name", "last_name", "middle_name", "",
                     "+819012345678", "position", id="email is empty"),
        pytest.param("first_name", "last_name", "middle_name", "email",
                     "+819012345678", "position", id="email is invalid"),
        pytest.param("first_name", "last_name", "middle_name",
                     "email@example.com", "aaa", "position", id="phone is invalid"),
        pytest.param("first_name", "last_name", "middle_name", "email@example.com",
                     "+819012345678", "~aaa", id="position is invalid"),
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
        pytest.param(RoleId.USER_ADMIN, RoleId.USER_ADMIN,
                     status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_ADMIN, RoleId.USER_EDITOR,
                     status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_ADMIN, RoleId.USER_VIEWER,
                     status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_ADMIN, RoleId.USER_DOWNLOADABLE_VIEWER,
                     status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_ADMIN,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_EDITOR,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_VIEWER,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_ADMIN,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_EDITOR,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_VIEWER,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(RoleId.USER_VIEWER, RoleId.USER_DOWNLOADABLE_VIEWER,
                     status.HTTP_403_FORBIDDEN, id="fail"),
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
    company = create_company_v2(db=db, plan_id=PlanId.PAID_UNLIMITED, active_features=[
                                CompanyFeatureId.MANAGE_USER_PERMISSION.value])
    department = create_department_v2(
        db=db, company_id=company.uuid, name="開発部")
    user1_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=updater_role_id,
    )

    user2_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=RoleId.USER_VIEWER,
        departments=[department],
    )
    db.commit()

    data = dict(
        first_name="太郎",
        last_name="テスト",
        middle_name="ミドル",
        position="ポジション",
        phone="+819012345678",
        role_id=updated_user_role_id,
        department_id_list=[department.uuid],
        is_subscribe=False
    )

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users/{user2_info['user'].uuid}",  # noqa
        headers=user1_info["token_headers"],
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
        assert user["departments"][0]["name"] == "開発部"
        assert user["is_subscribe"] == data["is_subscribe"]


@pytest.mark.parametrize(
    ["first_name", "last_name", "middle_name", "phone", "position"],
    [
        pytest.param("", "last_name", "middle_name", "+819012345678",
                     "position", id="first_name is empty"),
        pytest.param("first,name", "last_name", "middle_name",
                     "+819012345678", "position", id="first_name has comma"),
        pytest.param("first_name", "", "middle_name",
                     "+819012345678", "position", id="last_name is empty"),
        pytest.param("first_name", "last,name", "middle_name",
                     "+819012345678", "position", id="last_name has comma"),
        pytest.param("first_name", "last_name", "middle,name",
                     "+819012345678", "position", id="middle_name has comma"),
        pytest.param("first_name", "last_name", "middle_name",
                     "aaa", "position", id="phone is invalid"),
        pytest.param("first_name", "last_name", "middle_name",
                     "+819012345678", "~aaa", id="position is invalid"),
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
    company = create_company_v2(db=db, active_features=[
                                CompanyFeatureId.MANAGE_USER_PERMISSION.value])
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
        "is_subscribe": True,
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
        pytest.param(RoleId.USER_DOWNLOADABLE_VIEWER,
                     status.HTTP_403_FORBIDDEN, id="fail"),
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
        pytest.param(RoleId.USER_DOWNLOADABLE_VIEWER,
                     status.HTTP_403_FORBIDDEN, id="fail"),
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
    expected_status,
    mocker
):
    mocker.patch('app.core.auth.create_clerk_user',
                 return_value={'status': 'success'})
    company = create_company_v2(db=db, active_features=[
                                CompanyFeatureId.MANAGE_USER_PERMISSION.value])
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
        "is_subscribe": ["配信する", "配信しない", "配信しない"],
        "is_new": ["", "新規", ""],
    }).to_csv(header=["email", "last_name", "first_name", "middle_name", "departments", "position", "phone", "role", "is_subscribe", "is_new"])
    files = {'file': ('test.csv', csv_data, 'text/csv')}

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users/csv/upload",
        headers=user_info["token_headers"],
        files=files,
    )
    assert r.status_code == expected_status


@pytest.mark.parametrize(
    ["active_features", "override_key", "override_value", "expected_status"],
    [
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value],
                     "", "", status.HTTP_200_OK, id="success"),
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value], "departmentUuids", [
            "xxx"], status.HTTP_400_BAD_REQUEST, id="fail"),
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value], "departmentUuids", [
            0], status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value], "dynamicListIds", [
            "xxx"], status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value],
                     "dynamicListIds", [0], status.HTTP_400_BAD_REQUEST, id="fail"),
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value], "tagIds", [
            "xxx"], status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value],
                     "tagIds", [0], status.HTTP_400_BAD_REQUEST, id="fail"),
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value], "assigneeUsers", [
            "xxx"], status.HTTP_400_BAD_REQUEST, id="fail"),
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value], "assigneeUsers", [
            0], status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
        pytest.param([], "", "", status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_create_search_criteria(
    client: TestClient,
    teardown_before_test,
    teardown,
    db: Session,
    active_features,
    expected_status,
    override_key,
    override_value
) -> None:
    company = create_company_v2(
        db=db,
        plan_id=PlanId.PAID_UNLIMITED,
        active_features=active_features,
    )
    department = create_department_v2(
        db=db, company_id=company.uuid, name="開発部")
    tag = create_tag_v2(db=db, company_id=company.uuid, name="test")
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
    )
    dynamic_list = create_dynamic_list_v2(
        db=db, company_id=company.uuid, created_by=user_info["user"].uuid)
    db.commit()

    data = {
        "name": "test",
        "criteria": {
            "createdAtStartDate": "2025-03-01",
            "createdAtEndDate": "2025-03-02",
            "departmentUuids": [department.uuid],
            "dynamicListIds": [dynamic_list.id],
            "isLatestOnly": "false",
            "manufacturerName": "manufacturerName",
            "productCode": "productCode",
            "productName": "productName",
            "revisedAtStartDate": "2025-04-01",
            "revisedAtEndDate": "2025-04-02",
            "sdsName": "sdsName",
            "statusGroupId": ["test"],
            "tagIds": [tag.id],
            "assigneeUsers": [user_info["user"].uuid],
        }
    }

    if override_key:
        data["criteria"][override_key] = override_value

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users/{user_info['user'].uuid}/search-criteria",
        headers=user_info["token_headers"],
        json=data,
    )
    response = r.json()

    assert r.status_code == expected_status
    if r.status_code == status.HTTP_200_OK:
        assert response["uuid"] is not None
        assert response["name"] == data["name"]
        assert response["criteria"]["createdAtStartDate"] == data["criteria"]["createdAtStartDate"]
        assert response["criteria"]["createdAtEndDate"] == data["criteria"]["createdAtEndDate"]
        assert response["criteria"]["departmentUuids"][0] == department.uuid
        assert response["criteria"]["dynamicListIds"][0] == dynamic_list.id
        assert response["criteria"]["isLatestOnly"] is False
        assert response["criteria"]["manufacturerName"] == data["criteria"]["manufacturerName"]
        assert response["criteria"]["productCode"] == data["criteria"]["productCode"]
        assert response["criteria"]["productName"] == data["criteria"]["productName"]
        assert response["criteria"]["revisedAtStartDate"] == data["criteria"]["revisedAtStartDate"]
        assert response["criteria"]["revisedAtEndDate"] == data["criteria"]["revisedAtEndDate"]
        assert response["criteria"]["sdsName"] == data["criteria"]["sdsName"]
        assert response["criteria"]["statusGroupId"][0] == "test"
        assert response["criteria"]["tagIds"][0] == tag.id
        assert response["criteria"]["assigneeUsers"][0] == user_info["user"].uuid


@pytest.mark.parametrize(
    ["name", "expected_status"],
    [
        pytest.param("123456789012345678901234567890123456789012345678",
                     status.HTTP_200_OK, id="success"),
        pytest.param("1234567890123456789012345678901234567890123456789",
                     status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
        pytest.param("", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
        pytest.param("same name", status.HTTP_400_BAD_REQUEST, id="fail"),
    ],
)
def test_create_search_criteria_name(
    client: TestClient,
    teardown_before_test,
    teardown,
    db: Session,
    name,
    expected_status
):
    company = create_company_v2(
        db=db,
        plan_id=PlanId.PAID_UNLIMITED,
        active_features=[CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value],
    )
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
    )
    crud.user_search_criteria.create(db=db, obj_in=UserSearchCriteriaCreate(
        company_id=company.uuid,
        user_id=user_info["user"].uuid,
        name="same name",
        criteria={},
    ))
    db.commit()

    data = {
        "name": name,
        "criteria": {}
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users/{user_info['user'].uuid}/search-criteria",
        headers=user_info["token_headers"],
        json=data,
    )
    assert r.status_code == expected_status


@pytest.mark.parametrize(
    ["active_features", "name", "expected_status"],
    [
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value],
                     "test", status.HTTP_200_OK, id="success"),
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value],
                     "123456789012345678901234567890123456789012345678", status.HTTP_200_OK, id="success"),
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value], "1234567890123456789012345678901234567890123456789",
                     status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail_too_long"),
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value],
                     "same name", status.HTTP_400_BAD_REQUEST, id="fail_name_exists"),
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value],
                     "", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail_empty"),
        pytest.param([], "test", status.HTTP_403_FORBIDDEN,
                     id="fail_no_active_feature"),
    ],
)
def test_update_search_criteria_name(
    client: TestClient,
    teardown_before_test,
    teardown,
    db: Session,
    active_features,
    name,
    expected_status,
):
    company = create_company_v2(
        db=db,
        plan_id=PlanId.PAID_UNLIMITED,
        active_features=active_features,
    )
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
    )
    # create other search criteria with the same name
    crud.user_search_criteria.create(db=db, obj_in=UserSearchCriteriaCreate(
        company_id=company.uuid,
        user_id=user_info["user"].uuid,
        name="same name",
        criteria={},
    ))
    # create search criteria to be updated
    criteria = crud.user_search_criteria.create(db=db, obj_in=UserSearchCriteriaCreate(
        company_id=company.uuid,
        user_id=user_info["user"].uuid,
        name="xxx",
        criteria={},
    ))
    db.commit()

    data = {
        "name": name,
        "criteria": {}
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users/{user_info['user'].uuid}/search-criteria/{criteria.uuid}",
        headers=user_info["token_headers"],
        json=data,
    )
    assert r.status_code == expected_status


@pytest.mark.parametrize(
    ["active_features", "expected_status"],
    [
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value],
                     status.HTTP_200_OK, id="success"),
        pytest.param([], status.HTTP_403_FORBIDDEN, "", id="fail"),
    ],
)
def delete_user_search_criteria(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    active_features,
    expected_status
):
    company = create_company_v2(
        db=db,
        plan_id=PlanId.PAID_UNLIMITED,
        active_features=active_features,
    )
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
    )
    criteria = crud.user_search_criteria.create(db=db, obj_in=UserSearchCriteriaCreate(
        company_id=company.uuid,
        user_id=user_info["user"].uuid,
        name="test",
        criteria={},
    ))
    db.commit()

    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users/{user_info['user'].uuid}/search-criteria/{criteria.uuid}",
        headers=user_info["token_headers"],
    )
    assert r.status_code == expected_status


@pytest.mark.parametrize(
    ["active_features", "expected_status"],
    [
        pytest.param([CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value],
                     status.HTTP_200_OK, id="success"),
        pytest.param([], status.HTTP_403_FORBIDDEN, "", id="fail"),
    ],
)
def get_user_search_criteria(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    active_features,
    expected_status
):
    company = create_company_v2(
        db=db,
        plan_id=PlanId.PAID_UNLIMITED,
        active_features=active_features,
    )
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
    )
    criteria = crud.user_search_criteria.create(db=db, obj_in=UserSearchCriteriaCreate(
        company_id=company.uuid,
        user_id=user_info["user"].uuid,
        name="test",
        criteria={},
    ))
    db.commit()

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/users/{user_info['user'].uuid}/search-criteria",
        headers=user_info["token_headers"],
    )
    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        response = r.json()
        assert response["uuid"] == criteria.uuid
        assert response["name"] == criteria.name
        assert response["criteria"] == criteria.criteria
        assert response["created_at"] is not None
        assert response["updated_at"] is not None
        assert response["deleted_at"] is None
