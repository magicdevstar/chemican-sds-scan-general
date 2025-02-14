import pytest

from datetime import datetime, timezone

from app import crud, schemas
from app.core.config import settings
from app.constant.enum import PlanId, RoleId

from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.tests.constant.seed import customer_company_other_tag_color, customer_company_other_tag_name
from app.tests.utils.company import create_company_v2, create_user_v2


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
    role_id,
    expected_status,
    db: Session,
    teardown,
) -> None:
    company = create_company_v2(db=db)
    user_info = create_user_v2(db=db, client=client, company_id=company.uuid, role_id=role_id)
    db.commit()

    data = {
        "name": customer_company_other_tag_name,
        "color": customer_company_other_tag_color,
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/tags",
        json=data,
        headers=user_info["token_headers"],
    )
    assert r.status_code == expected_status
    if r.status_code == 200:
        created_tag = r.json()
        tag = crud.tag.get_by_name(
            db=db, name=data["name"], company_id=company.uuid)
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
    role_id,
    expected_status,
    db: Session,
    teardown,
) -> None:
    company = create_company_v2(db=db, plan_id=PlanId.PAID_UNLIMITED)
    user_info = create_user_v2(db=db, client=client, company_id=company.uuid, role_id=role_id)

    db.flush()
    data = schemas.tag.TagCreate(
        company_id=str(company.uuid),
        name=str(customer_company_other_tag_name),
        color=0
    )

    tag = crud.tag.create(db=db, obj_in=data)
    db.commit()

    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/tags/{tag.id}",
        headers=user_info["token_headers"],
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
    role_id,
    expected_status,
    db: Session,
    teardown,
) -> None:
    company = create_company_v2(db=db, plan_id=PlanId.PAID_UNLIMITED)
    user_info = create_user_v2(db=db, client=client, company_id=company.uuid, role_id=role_id)
    db.flush()
    data = schemas.tag.TagCreate(
        company_id=str(company.uuid),
        name=str(customer_company_other_tag_name),
        color=0,
    )

    tag = crud.tag.create(db=db, obj_in=data)
    db.commit()

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/tags/{tag.id}",
        headers=user_info["token_headers"],
        json=data.dict(),
    )
    response = r.json()
    assert r.status_code == expected_status
