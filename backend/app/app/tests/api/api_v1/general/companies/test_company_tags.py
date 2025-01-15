import uuid
import pytest

from datetime import datetime, timedelta, timezone

from app import crud, schemas
from app.constant.constant import ACCESS_TOKEN_EXPIRE_MINUTES
from app.core.config import settings
from app.constant.enum import PlanId, RoleId

from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.core.security import generate_jwt_token
from app.tests.utils.utils import random_email
from app.tests.constant.seed import customer_company_other_tag_color, customer_company_other_tag_name


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
        pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_EDITOR, status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_create_company_tag(
    client: TestClient,
    teardown_before_test,
    create_company,
    role_id,
    expected_status,
    db: Session,
    teardown,
) -> None:
    user_email = random_email()
    user_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=user_uuid,
        first_name="test",
        last_name="test",
        middle_name="",
        email=user_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=create_company.uuid,
        role_id=role_id,
        phone="+819012345678",
        position="",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )

    data = {
        "name": customer_company_other_tag_name,
        "color": customer_company_other_tag_color,
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/tags",
        json=data,
        headers={"Authorization": f"Bearer {access_token}"},
    )
    assert r.status_code == expected_status
    if (r.status_code == 200):
        created_tag = r.json()
        tag = crud.tag.get_by_name(
            db=db, name=data["name"], company_id=create_company.uuid)
        assert tag
        assert tag.name == created_tag["name"]


def test_get_company_tag(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:

    normal_user_token_headers["X-Forwarded-For"] = "127.0.0.1"
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/tags",
        headers=normal_user_token_headers,
    )
    response = r.json()
    assert r.status_code == 200

    assert isinstance(response, list)
    i = 1
    for tag in response:
        assert 'name' in tag  # Ensure 'name' key exists in each tag
        assert tag['name'] == str(i)
        i += 1


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
        pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_EDITOR, status.HTTP_200_OK, id="success"),
    ],
)
def test_delete_company_tag(
    client: TestClient,
    teardown_before_test,
    create_company,
    role_id,
    expected_status,
    db: Session,
    teardown,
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
    create_company = crud.company.create(db, obj_in=company_in)  # noqa: F841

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
        role_id=role_id,
        phone="+819012345678",
        position="",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.flush()
    data = schemas.tag.TagCreate(
        company_id=str(create_company.uuid),
        name=str(customer_company_other_tag_name),
        color=0
    )

    tag = crud.tag.create(db=db, obj_in=data)
    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )

    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/tags/{tag.id}",
        headers={"Authorization": f"Bearer {access_token}"},
    )
    response = r.json()
    assert r.status_code == expected_status


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
        pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_EDITOR, status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_put_company_tag(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    role_id,
    expected_status,
    db: Session,
    teardown,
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
    create_company = crud.company.create(db, obj_in=company_in)  # noqa: F841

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
        role_id=role_id,
        phone="+819012345678",
        position="",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.flush()
    data = schemas.tag.TagCreate(
        company_id=str(create_company.uuid),
        name=str(customer_company_other_tag_name),
        color=0,
    )

    tag = crud.tag.create(db=db, obj_in=data)
    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/tags/{tag.id}",
        headers={"Authorization": f"Bearer {access_token}"},
        json=data.dict(),
    )
    response = r.json()
    assert r.status_code == expected_status
