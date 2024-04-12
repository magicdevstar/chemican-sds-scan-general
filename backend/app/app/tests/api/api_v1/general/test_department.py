from datetime import datetime, timezone, timedelta
import uuid

import pytest

from app.core.config import settings
from app.constant.enum import PlanId, RoleId
from app.constant.constant import ACCESS_TOKEN_EXPIRE_MINUTES
from app.core.security import generate_jwt_token
from app.tests.utils.utils import random_email
from app import crud, schemas, models

from fastapi.testclient import TestClient
from fastapi import status
from sqlalchemy.orm import Session


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "department_name", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, "品質保証部", status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, "", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
      pytest.param(RoleId.USER_EDITOR, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.MANAGER, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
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
    company_uuid = str(uuid.uuid4())
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=company_uuid,
        next_paid_at=None,
        plan_id=PlanId.ENTERPRISE,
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
        department="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    data = dict(
        name=department_name
    )

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/departments",  # noqa
        headers={"Authorization": f"Bearer {access_token}"},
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
      pytest.param(RoleId.USER_EDITOR, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.MANAGER, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, "品質保証部", status.HTTP_403_FORBIDDEN, id="fail"),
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
    company_uuid = str(uuid.uuid4())
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=company_uuid,
        next_paid_at=None,
        plan_id=PlanId.ENTERPRISE,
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
        department="-",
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
    data = dict(
        name=department_name
    )

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/departments/{department_id}",  # noqa
        headers={"Authorization": f"Bearer {access_token}"},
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
      pytest.param(RoleId.ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.MANAGER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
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
    company_uuid = str(uuid.uuid4())
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=company_uuid,
        next_paid_at=None,
        plan_id=PlanId.ENTERPRISE,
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
        department="-",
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

    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )

    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/departments/{department_id}",  # noqa
        headers={"Authorization": f"Bearer {access_token}"},
    )

    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        departments = db.query(models.department.Department).filter(models.department.Department.company_id == company_uuid).filter(models.department.Department.deleted_at.is_(None)).all()
        assert len(departments) == 0

