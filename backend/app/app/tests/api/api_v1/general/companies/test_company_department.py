from datetime import datetime, timezone

import pytest

from app.core.config import settings
from app.constant.enum import RoleId
from app import crud, schemas, models

from fastapi.testclient import TestClient
from fastapi import status
from sqlalchemy.orm import Session

from app.tests.utils.company import create_company_v2, create_department_v2, create_user_v2


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "department_name", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, "品質保証部", status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, "", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
      pytest.param(RoleId.USER_ADMIN, "a,b", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
      pytest.param(RoleId.USER_EDITOR, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_create_company_department(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
    role_id,
    department_name,
    expected_status,
    mocker,
) -> None:
    company = create_company_v2(db=db)
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id,
    )
    db.commit()

    data = dict(
        name=department_name
    )

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/departments",  # noqa
        headers=user_info["token_headers"],
        json=data,
    )
    department = r.json()

    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        assert department["name"] == department_name


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "department_name", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, "品質保証部", status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, "", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
      pytest.param(RoleId.USER_ADMIN, "a,b", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
      pytest.param(RoleId.USER_EDITOR, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_update_company_department(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
    role_id,
    department_name,
    expected_status,
    mocker,
) -> None:
    company = create_company_v2(db=db)
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id,
    )
    db.commit()

    department = create_department_v2(db=db, company_id=company.uuid, name="開発部門")

    obj_in_department_user = schemas.DepartmentUserCreate(
        department_id=department.uuid,
        user_id=user_info["user"].uuid,
    )
    crud.department_user.create(db, obj_in=obj_in_department_user)

    db.commit()

    data = dict(
        name=department_name
    )

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/departments/{department.uuid}",  # noqa
        headers=user_info["token_headers"],
        json=data,
    )
    department = r.json()

    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        assert department["name"] == department_name
        

@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_delete_company_department(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
) -> None:
    company = create_company_v2(db=db)
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id,
    )
    department = create_department_v2(db=db, company_id=company.uuid, name="開発部門")
    db.commit()

    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/departments/{department.uuid}",  # noqa
        headers=user_info["token_headers"],
    )

    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        departments = (db
                       .query(models.department.Department)
                       .filter(models.department.Department.company_id == company.uuid)
                       .filter(models.department.Department.deleted_at.is_(None))
                       .all())
        assert len(departments) == 0


def test_duplicate_name_company_department(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    mocker,
) -> None:
    company = create_company_v2(db=db)
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=RoleId.USER_ADMIN,
    )
    db.commit()

    department = create_department_v2(db=db, company_id=company.uuid, name="開発部門")

    data = dict(
        name="開発部門"
    )

    r1 = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/departments",  # noqa
        headers=user_info["token_headers"],
        json=data,
    )

    r2 = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/departments/{department.uuid}",  # noqa
        headers=user_info["token_headers"],
        json=data,
    )

    assert r1.status_code == status.HTTP_400_BAD_REQUEST
    assert r2.status_code == status.HTTP_400_BAD_REQUEST
