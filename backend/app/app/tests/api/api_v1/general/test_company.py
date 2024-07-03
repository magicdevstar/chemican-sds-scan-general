import base64
import re
import time
import uuid
from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace

import pytest
from app import crud, models, schemas
from app.constant.constant import ACCESS_TOKEN_EXPIRE_MINUTES
from app.constant.enum import (LanguageId, PlanId, RoleId,
                               Section2GHSCategoryId, Section2GHSItemId,
                               StatusId)
from app.core.config import settings
from app.core.security import generate_jwt_token
from app.tests.constant.regex import pattern_uuid
from app.tests.constant.seed import (customer_company_other_tag_name,
                                     customer_company_other_tag_color,
                                     customer_company_other_update_tag_name,
                                     customer_company_other_user_email,
                                     customer_company_other_user_name,
                                     customer_company_other_user_phone,
                                     customer_company_other_user_position,
                                     customer_company_sds_note,
                                     customer_company_sds_uuid)
from app.tests.utils.utils import random_email
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session, joinedload
from fastapi import status
from app.tests.utils.company import (create_company_v2,
                                     create_department_v2,
                                     create_sds_v2,
                                     create_user_v2,
                                     user_authentication_headers,
                                     )
from app.tests.utils.utils import random_email


def test_get_company_sdses_success_with_keyword_from_name_column(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keyword_list=消毒液&has_product=true&has_section1=false&has_section2=false&has_section3=true&has_section8=false&has_section8_acgih=false&has_section8_jsoh=false&has_section8_dnel_dmel=false&has_section9=false&has_section14=false&has_section15=false&has_user_reanalysis_comment=true",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note
        assert sds["admin_note"] == create_sds_assort.admin_note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_keyword_from_cas_number_column(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keyword_list=123-111-4444&has_product=true&has_section1=false&has_section2=false&has_section3=true&has_section8=false&has_section8_acgih=false&has_section8_jsoh=false&has_section8_dnel_dmel=false&has_section9=false&has_section14=false&has_section15=false&has_user_reanalysis_comment=true",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note
        assert sds["admin_note"] == create_sds_assort.admin_note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_keyword_from_chemical_name_column(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keyword_list=エタノール&has_product=true&has_section1=false&has_section2=false&has_section3=true&has_section8=false&has_section8_acgih=false&has_section8_jsoh=false&has_section8_dnel_dmel=false&has_section9=false&has_section14=false&has_section15=false&has_user_reanalysis_comment=true",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note
        assert sds["admin_note"] == create_sds_assort.admin_note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_keyword_from_filename_column(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keyword_list=test&has_product=true&has_section1=false&has_section2=false&has_section3=true&has_section8=false&has_section8_acgih=false&has_section8_jsoh=false&has_section8_dnel_dmel=false&has_section9=false&has_section14=false&has_section15=false&has_user_reanalysis_comment=true",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note
        assert sds["admin_note"] == create_sds_assort.admin_note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_with_department_filtering(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?department_id_list={create_sds_assort.departments[0].uuid}&has_product=true&has_section1=false&has_section2=false&has_section3=true&has_section8=false&has_section8_acgih=false&has_section8_jsoh=false&has_section8_dnel_dmel=false&has_section9=false&has_section14=false&has_section15=false&has_user_reanalysis_comment=true",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()
    assert r.status_code == 200
    assert len(response["sdses"]) == 1
    assert response["sdses"][0]["uuid"] == create_sds_assort.uuid

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?department_id_list=abcdefgh-abcd-abcd-abcd-abcdefghijkl&has_product=true&has_section1=false&has_section2=false&has_section3=true&has_section8=false&has_section8_acgih=false&has_section8_jsoh=false&has_section8_dnel_dmel=false&has_section9=false&has_section14=false&has_section15=false&has_user_reanalysis_comment=true",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()
    assert r.status_code == 200
    assert len(response["sdses"]) == 0


def test_get_company_sdses_fail_with_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keyword_list=no_data&has_product=true&has_section1=false&has_section2=false&has_section3=true&has_section8=false&has_section8_acgih=false&has_section8_jsoh=false&has_section8_dnel_dmel=false&has_section9=false&has_section14=false&has_section15=false&has_user_reanalysis_comment=true",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 0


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
        assert user["department"] == create_user.department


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
    ["role_id", "name", "phone", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, "株式会社ABC", "+81309876543", status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, "", "+81309876543", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
      pytest.param(RoleId.USER_ADMIN, "株式会社ABC", "", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
      pytest.param(RoleId.USER_EDITOR, "株式会社ABC", "+81309876543", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, "株式会社ABC", "+81309876543", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, "株式会社ABC", "+81309876543", status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, "株式会社ABC", "+81309876543", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, "株式会社ABC", "+81309876543", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, "株式会社ABC", "+81309876543", status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_update_company(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    role_id,
    name,
    phone,
    expected_status,
    db: Session,
    teardown,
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
    create_company = crud.company.create(db, obj_in=company_in)  # noqa: F841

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
    data = {
        "name": name,
        "phone": phone,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}",  # noqa
        json=data,
        headers={"Authorization": f"Bearer {access_token}"},
    )

    assert r.status_code == expected_status

    if expected_status != status.HTTP_200_OK:
        return
    create_company = db.merge(create_company)
    updated_company = crud.company.get_by_uuid(
        db=db, uuid=company_uuid,)
    if updated_company is None:
        raise Exception

    assert r.status_code == 200
    assert updated_company.name == data["name"]
    assert updated_company.phone == data["phone"]
    assert updated_company.customer_id == create_company.customer_id
    assert updated_company.subscription_id == create_company.subscription_id
    assert updated_company.subscribed_at == create_company.subscribed_at
    assert updated_company.next_paid_at == create_company.next_paid_at
    assert updated_company.renewed_at == create_company.renewed_at
    assert updated_company.plan_id == create_company.plan_id
    assert updated_company.deleted_at == create_company.deleted_at


def test_update_company_fail_when_other_company_user_request(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_subscribed_free_other_company,
    create_other_company_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "name": "株式会社ABC",
        "phone": "+81309876543",
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_other_company.uuid}",  # noqa
        json=data,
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
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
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
        first_name="",
        last_name="",
        middle_name="",
        email=user1_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=company_uuid,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        department="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user1_in)  # noqa: F841

    user2_email = random_email()
    user2_uuid = str(uuid.uuid4())
    user2_in = schemas.UserCreate(
        uuid=user2_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=user2_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=company_uuid,
        role_id=RoleId.USER_VIEWER,
        phone="03-1111-1111",
        position="-",
        department="-",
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
      pytest.param(RoleId.USER_ADMIN, RoleId.ADMIN, status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
      pytest.param(RoleId.USER_ADMIN, RoleId.MANAGER, status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
      pytest.param(RoleId.USER_ADMIN, RoleId.SUPERVISOR, status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
      pytest.param(RoleId.USER_ADMIN, RoleId.ASSISTANT, status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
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
        "app.api.api_v1.endpoints.general.company.api_search_contact_by_email",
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
        "app.api.api_v1.endpoints.general.company.create_new_contact",
        return_value=SimpleNamespace(
            id="000000",
        ),
    )
    mocker.patch(
        "app.api.api_v1.endpoints.general.company.api_update_contact_status",
        return_value=SimpleNamespace(
            id="000000",
        ),
    )
    mocker.patch(
        "app.api.api_v1.endpoints.general.company.api_update_contact_properties",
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
        first_name="",
        last_name="",
        middle_name="",
        email=user_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=company_uuid,
        role_id=creator_role_id,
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
        assert user["department"] == ""
        for department in user["departments"]:
            assert department["uuid"] == department_id
            assert department["name"] == "開発部門"


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["updater_role_id", "updated_user_role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, RoleId.USER_EDITOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, RoleId.USER_VIEWER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, RoleId.ADMIN, status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
      pytest.param(RoleId.USER_ADMIN, RoleId.MANAGER, status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
      pytest.param(RoleId.USER_ADMIN, RoleId.SUPERVISOR, status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
      pytest.param(RoleId.USER_ADMIN, RoleId.ASSISTANT, status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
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
        phone="03-1111-1111",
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
        first_name="",
        last_name="",
        middle_name="",
        email=user1_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=company_uuid,
        role_id=updater_role_id,
        phone="03-1111-1111",
        position="-",
        department="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user1_in)  # noqa: F841

    user2_email = random_email()
    user2_uuid = str(uuid.uuid4())
    user2_in = schemas.UserCreate(
        uuid=user2_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=user2_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=company_uuid,
        role_id=RoleId.USER_VIEWER,
        phone="03-1111-1111",
        position="-",
        department="-",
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
        phone="090-0000-0000",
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


def test_delete_company_fail_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}",  # noqa
        headers=other_company_user_token_headers,
        json={},
    )

    assert 403 == r.status_code


def test_post_sds_get_signed_url_fail_with_storage_api(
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
    mocker.patch(
        "app.crud.crud_storage.put_signed_url",
        side_effect=Exception,
    )
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/get_signed_url",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "plan_id", "current_sds_amount", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, PlanId.FREE, 9, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.FREE, 10, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_100, 99, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_100, 100, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_300, 299, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_300, 300, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_500, 499, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_500, 500, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_1000, 999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_1000, 1000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_2500, 2499, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_2500, 2500, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_4000, 3999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_4000, 4000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_5000, 4999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_5000, 5000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_7500, 7499, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_7500, 7500, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_10000, 9999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_10000, 10000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_20000, 19999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_20000, 20000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_30000, 29999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_30000, 30000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_40000, 39999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_40000, 40000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_50000, 49999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_50000, 50000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_VIEWER, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_post_sds_get_signed_url(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    role_id,
    plan_id,
    current_sds_amount,
    expected_status,
    db: Session,
    teardown,
    mocker,
) -> None:
    # アップロード済みの枚数をテストケースごとに返す
    mocker.patch(
        "app.crud.sds.count_sdses",
        return_value=current_sds_amount,
    )
    mocker.patch(
        "app.crud.crud_storage.put_signed_url",
        return_value="https://mock.com",
    )

    company_uuid = str(uuid.uuid4())
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=company_uuid,
        next_paid_at=None,
        plan_id=plan_id,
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
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/get_signed_url",  # noqa
            headers={"Authorization": f"Bearer {access_token}"},
            json=[sds],
        )

    assert r.status_code == expected_status


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "plan_id", "current_sds_amount", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, PlanId.FREE, 9, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.FREE, 10, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_100, 99, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_100, 100, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_300, 299, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_300, 300, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_500, 499, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_500, 500, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_1000, 999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_1000, 1000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_2500, 2499, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_2500, 2500, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_4000, 3999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_4000, 4000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_5000, 4999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_5000, 5000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_7500, 7499, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_7500, 7500, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_10000, 9999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_10000, 10000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_20000, 19999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_20000, 20000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_30000, 29999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_30000, 30000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_40000, 39999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_40000, 40000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_50000, 49999, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_50000, 50000, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_VIEWER, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, PlanId.PAID_UNLIMITED, 10000000, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_post_sds(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    plan_id,
    role_id,
    current_sds_amount,
    expected_status,
    db: Session,
    teardown,
    mocker,
) -> None:
    # アップロード済みの枚数をテストケースごとに返す
    mocker.patch(
        "app.crud.sds.count_sdses",
        return_value=current_sds_amount,
    )

    # hubspotのmock
    mocker.patch(
        "app.api.api_v1.endpoints.general.company.api_search_contact_by_email",
        return_value=SimpleNamespace(
            total=1,
            results=[SimpleNamespace(id="000000")]
        ),
    )
    mocker.patch(
        "app.api.api_v1.endpoints.general.company.create_new_contact",
        return_value=SimpleNamespace(
            id="000000",
        ),
    )
    mocker.patch(
        "app.api.api_v1.endpoints.general.company.api_update_contact_status",
        return_value=SimpleNamespace(
            id="000000",
        ),
    )
    mocker.patch(
        "app.api.api_v1.endpoints.general.company.api_update_contact_properties",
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
        plan_id=plan_id,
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
    sds_uuid = str(uuid.uuid4())
    filename = "sample_ja.pdf"
    timestamp = int(time.time())
    upload_filename = f"{timestamp}.{filename}"

    sds = {
        "sds_uuid": sds_uuid,
        "filename": filename,
        "replaced_name": filename,
        "timestamp": timestamp,
        "upload_filename": upload_filename,
        "note": customer_company_sds_note,
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/sdses",  # noqa
        headers={"Authorization": f"Bearer {access_token}"},
        json={"sds_list": [sds], "department_id_list": [department_id]},
    )

    assert r.status_code == expected_status

    if expected_status != status.HTTP_200_OK:
        return

    sdses = crud.sds.get_sdses(
        db=db,
        company_id=company_uuid,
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
    )

    assert len(sdses) == 1
    for sds in sdses:
        assert sds.uuid == sds_uuid
        assert sds.name == filename
        assert sds.replaced_name == filename
        assert sds.company_id == company_uuid
        assert sds.updated_by == user_uuid
        assert sds.deleted_at is None
        assert sds.published_at is None
        assert sds.note == customer_company_sds_note
        assert sds.admin_note == ""
        assert sds.status_id == StatusId.ASSORT_DONE

        assert sds.id != 0
        assert sds.note == "備考欄です"
        assert sds.published_at is None
        assert sds.revised_at is None
        assert sds.timestamp is not None

        sds_section_updated_by_ai = crud.sds_section_update_by_ai.get(
            db=db,
            sds_id=sds.uuid,
        )
        assert sds_section_updated_by_ai is not None


@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_EDITOR, status.HTTP_400_BAD_REQUEST),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK),
    ]
)
def test_post_sds_with_other_department(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    role_id,
    expected_status,
    db: Session,
    teardown,
    mocker,
) -> None:
    # アップロード済みの枚数をテストケースごとに返す
    mocker.patch(
        "app.crud.sds.count_sdses",
        return_value=0,
    )

    # hubspotのmock
    mocker.patch(
        "app.api.api_v1.endpoints.general.company.api_search_contact_by_email",
        return_value=SimpleNamespace(
            total=1,
            results=[SimpleNamespace(id="000000")]
        ),
    )
    mocker.patch(
        "app.api.api_v1.endpoints.general.company.create_new_contact",
        return_value=SimpleNamespace(
            id="000000",
        ),
    )
    mocker.patch(
        "app.api.api_v1.endpoints.general.company.api_update_contact_status",
        return_value=SimpleNamespace(
            id="000000",
        ),
    )

    company = create_company_v2(db=db)
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id
    )
    other_department = create_department_v2(db=db, company_id=company.uuid, name="他部署")

    sds_uuid = str(uuid.uuid4())
    filename = "sample_ja.pdf"
    timestamp = int(time.time())
    upload_filename = f"{timestamp}.{filename}"
    sds = {
        "sds_uuid": sds_uuid,
        "filename": filename,
        "replaced_name": filename,
        "timestamp": timestamp,
        "upload_filename": upload_filename,
        "note": customer_company_sds_note,
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses",  # noqa
        headers=user_info["token_headers"],
        json={"sds_list": [sds], "department_id_list": [other_department.uuid]},
    )
    assert r.status_code == expected_status

def test_get_company_sds_data_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    mock_get_signed_url_success,
    mock_get_file_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sds/{customer_company_sds_uuid}/pdf",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert f"b'{response['data']}'" == f"{base64.b64encode(b'success')}"


def test_get_company_sds_data_fail_with_storage_error(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    mock_get_signed_url_success,
    mock_get_file_fail,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sds/{customer_company_sds_uuid}/pdf",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


def test_get_company_sds_data_fail_with_wrong_uuid(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    mock_get_signed_url_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sds/wrong_uuid/pdf",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


def test_get_company_sds_data_fail_with_request_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    mock_get_signed_url_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sds/{customer_company_sds_uuid}/pdf",  # noqa
        headers=other_company_user_token_headers,
    )
    r.json()

    assert r.status_code == 403


def test_get_company_sdses_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?has_product=true",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note
        assert sds["admin_note"] == create_sds_assort.admin_note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1

        assert sds["sds_section14"] is None


def test_get_company_sdses_success_without_assistant_log(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?has_product=true",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note
        assert sds["admin_note"] == create_sds_assort.admin_note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_count_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/count",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert response["total"] == 1


def test_get_company_sdses_fail_with_request_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses",  # noqa
        headers=other_company_user_token_headers,
    )

    assert r.status_code == 403

def test_update_company_sdses_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_departments,
    create_company_tags,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses",
        json={
            "sds_uuid_list": [create_sds_assort.uuid],
            "add_department_id_list": [create_departments[0].uuid],
            "add_tag_id_list": [create_company_tags[0].id],
        },
        headers=normal_user_token_headers,
    )
    sds = (db.query(models.Sds)
           .options(joinedload(models.Sds.departments))
           .options(joinedload(models.Sds.tags))
           .filter(models.Sds.uuid == create_sds_assort.uuid).first())

    assert r.status_code == 200
    assert create_departments[0].uuid in [d.uuid for d in sds.departments]
    assert create_company_tags[0].id in [t.id for t in sds.tags]

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses",
        json={
            "sds_uuid_list": [create_sds_assort.uuid],
            "delete_department_id_list": [create_departments[0].uuid],
            "delete_tag_id_list": [create_company_tags[0].id],
        },
        headers=normal_user_token_headers,
    )
    sds = (db.query(models.Sds)
           .options(joinedload(models.Sds.departments))
           .options(joinedload(models.Sds.tags))
           .filter(models.Sds.uuid == create_sds_assort.uuid).first())

    assert r.status_code == 200
    assert create_departments[0].uuid not in [d.uuid for d in sds.departments]
    assert create_company_tags[0].id not in [t.id for t in sds.tags]


@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_EDITOR, status.HTTP_400_BAD_REQUEST),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK),
    ]
)
def test_update_company_sdses_with_other_department(
    client: TestClient,
    teardown_before_test,
    role_id,
    expected_status,
    db: Session,
    teardown,
) -> None:
    company = create_company_v2(db=db)
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id,
    )
    sds = create_sds_v2(db=db, company=company, user=user_info["user"])
    other_department = create_department_v2(db=db, company_id=company.uuid, name="他部署")

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses",
        json={
            "sds_uuid_list": [sds.uuid],
            "add_department_id_list": [other_department.uuid],
            "add_tag_id_list": [],
        },
        headers=user_info["token_headers"],
    )
    assert r.status_code == expected_status

@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "status_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, StatusId.UPLOADING, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, StatusId.ASSORT, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, StatusId.ASSORT_DONE, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, StatusId.FIRST_CHECK_PROCESSING, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, StatusId.FIRST_CHECK_DONE, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, StatusId.SECOND_CHECK_PROCESSING, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_ADMIN, StatusId.SECOND_CHECK_DONE, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, StatusId.COMPLETED, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, StatusId.PROCESSED, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, StatusId.ERROR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, StatusId.ERROR_RECONFIRMATION, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, StatusId.COMPLETED, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_VIEWER, StatusId.COMPLETED, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, StatusId.COMPLETED, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, StatusId.COMPLETED, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, StatusId.COMPLETED, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, StatusId.COMPLETED, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses(
    client: TestClient,
    teardown_before_test,
    role_id,
    status_id,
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

    sds_uuid = str(uuid.uuid4())
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=sds_uuid,
        company_id=company_uuid,
        deleted_at=None,
        name="test.pdf",
        replaced_name="test.pdf",
        timestamp=19000000,
        created_by=user_uuid,
        created_department="開発",
        updated_by=user_uuid,
        published_at=date(2015, 4, 14),
        revised_at=date(2020, 4, 14),
        status_id=status_id,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="製品A",
                sds_id=sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=sds_uuid,
                    sds_product_id=0,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="",
                ),
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=0,
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=j,
                        category_id=1000000 + j,
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=0,
                                sds_id=sds_uuid,
                                sds_section2_id=0,
                                hazard_id=2000000 + j + k,
                            ) for k in range(5) if j in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    )
                    for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    composition_id=0,
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            is_stated=True,
                            concentration_inequality_sign=9,
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=sds_uuid,
                                    cas_number="123-111-4444",
                                    deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        name="田中商事株式会社",
                        address="東京都中央区築地1-2-3",
                        phone="012-333-333",
                        email="example@example.com",
                    ),
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        name="富士陶業株式会社",
                        address="静岡県大和1-3-3",
                        phone="084-587-8201",
                        email="example@example.com",
                    ),
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=sds_uuid,
                        sds_product_id=None,
                        category_concentration_id=200,
                        category_dust_id=200,
                        category_dust_respirable_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                        sds_id=sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=sds_uuid,
                        sds_product_id=None,
                        category_user_id=200,
                        category_term_id=200,
                        category_dust_route_id=200,
                        category_measurement_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                sds_id=sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                        sds_id=sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=sds_uuid,
                        category_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                sds_id=sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                        sds_id=sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    ),
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    ),
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        flash_point=f"{k}",
                        unit_id=100,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        boiling_point=f"{k}",
                        unit_id=100,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section15_list=[
                    schemas.sds_section15.SdsSection15Create(
                        sds_id=sds_uuid,
                        sds_product_id=None,
                        law_id=100000000,
                        regulation1_id=200000000,
                        regulation2_id=200000000,
                        regulation3_id=200000000,
                        regulation4_id=200000000,
                        regulation5_id=200000000,
                        applicable=True,
                        text="AI入力",
                        material_list=[
                            schemas.sds_section15.SdsSection15MaterialCreate(
                                sds_id=sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section15.SdsSection15CasCreate(  # noqa E501
                                        sds_id=sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(db=db, obj_in=sds_in)  # noqa: F841

    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [sds_uuid]},
        headers={"Authorization": f"Bearer {access_token}"},
    )

    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        sds_list = crud.sds.get_sdses(
            db=db,
            company_id=company_uuid
        )
        assert len(sds_list) == 0


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["name", "phone", "expected_status"],
    [
      pytest.param("株式会社ABC", "+81309876543", status.HTTP_200_OK, id="success"),
    ],
)
def test_update_company_sds(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    name,
    phone,
    expected_status,
    db: Session,
    teardown,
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
    create_company = crud.company.create(db, obj_in=company_in)  # noqa: F841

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
        role_id=RoleId.USER_ADMIN,
        phone="03-1111-1111",
        position="-",
        department="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    sds_uuid = str(uuid.uuid4())
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=sds_uuid,
        company_id=company_uuid,
        deleted_at=None,
        name="test.pdf",
        replaced_name="test.pdf",
        timestamp=19000000,
        created_by=user_uuid,
        created_department="開発",
        updated_by=user_uuid,
        published_at=date(2015, 4, 14),
        revised_at=date(2020, 4, 14),
        status_id=StatusId.SECOND_CHECK_DONE,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="製品A",
                sds_id=sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=sds_uuid,
                    sds_product_id=0,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="",
                ),
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=0,
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=j,
                        category_id=1000000 + j,
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=0,
                                sds_id=sds_uuid,
                                sds_section2_id=0,
                                hazard_id=2000000 + j + k,
                            ) for k in range(5) if j in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    )
                    for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    composition_id=0,
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            is_stated=True,
                            concentration_inequality_sign=9,
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=sds_uuid,
                                    cas_number="123-111-4444",
                                    deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        name="田中商事株式会社",
                        address="東京都中央区築地1-2-3",
                        phone="012-333-333",
                        email="example@example.com",
                    ),
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        name="富士陶業株式会社",
                        address="静岡県大和1-3-3",
                        phone="084-587-8201",
                        email="example@example.com",
                    ),
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=sds_uuid,
                        sds_product_id=None,
                        category_concentration_id=200,
                        category_dust_id=200,
                        category_dust_respirable_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                        sds_id=sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=sds_uuid,
                        sds_product_id=None,
                        category_user_id=200,
                        category_term_id=200,
                        category_dust_route_id=200,
                        category_measurement_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                sds_id=sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                        sds_id=sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=sds_uuid,
                        category_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                sds_id=sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                        sds_id=sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    ),
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    ),
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        flash_point=f"{k}",
                        unit_id=100,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        boiling_point=f"{k}",
                        unit_id=100,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section15_list=[
                    schemas.sds_section15.SdsSection15Create(
                        sds_id=sds_uuid,
                        sds_product_id=None,
                        law_id=100000000,
                        regulation1_id=200000000,
                        regulation2_id=200000000,
                        regulation3_id=200000000,
                        regulation4_id=200000000,
                        regulation5_id=200000000,
                        applicable=True,
                        text="AI入力",
                        material_list=[
                            schemas.sds_section15.SdsSection15MaterialCreate(
                                sds_id=sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section15.SdsSection15CasCreate(  # noqa E501
                                        sds_id=sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(db=db, obj_in=sds_in)  # noqa: F841


    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    sds = crud.sds.get_sds(
        db=db,
        uuid=sds_uuid,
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
    )  # noqa: F841

    data = {
        "name": "test.pdf",
        "note": "test",
        "status_id": StatusId.PROCESSED,
        "product_name": "商品名",
        "published_at": datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": sds.sds_section14.id,
            "sds_id": sds_uuid,
            "un_number": "1294|1295",
        },
        "updated_by": user_uuid,
        "sds_section8_list": [
            {
                "id": section8.id,
                "sds_id": section8.sds_id,
                "skin_protection": "あり",
                "deleted_at": None,
            }
            for section8 in sds.sds_section8_list
        ],
        "products": [
            {
                "id": product.id,
                "sds_id": product.sds_id,
                "name": "乾燥剤0",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": importer.id,
                        "sds_id": importer.sds_id,
                        "sds_product_id": product.id,
                        "name": f"山下多商事株式会社0{i}",
                        "phone": f"01223000010{i}",
                        "address": f"東京都千代田区中央1-1-0{i}",
                        "email": f"{i}@example.com",
                        "deleted_at": None,
                    }
                    for i, importer in enumerate(product.sds_section1_importers)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": manufacturer.id,
                        "sds_id": manufacturer.sds_id,
                        "sds_product_id": product.id,
                        "name": f"山下工業株式会社0{i}",
                        "phone": f"01201112220{i}",
                        "address": f"千葉県千葉市西区1-22-0{i}",
                        "email": f"{i}@example.com",
                        "deleted_at": None,
                    }
                    for i, manufacturer in enumerate(product.sds_section1_manufacturers)
                ],
                "sds_section2_label": {
                    "id": product.sds_section2_label.id,
                    "sds_id": product.sds_section2_label.sds_id,
                    "sds_product_id": product.id,
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                    "deleted_at": None,
                },
                "sds_section2_list": [
                    {
                        "id": section2.id,
                        "sds_id": section2.sds_id,
                        "sds_product_id": product.id,
                        "deleted_at": None,
                        "item_id": section2.item_id,
                        "category_id": 9999999,
                        "sds_section2_hazard_list": [
                            {
                                "id": 0,
                                "sds_id": section2.sds_id,
                                "sds_section2_id": 0,
                                "hazard_id": 2000000 + section2.item_id + k,
                            }
                            for k in range(5) if section2.item_id in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    }
                    for section2 in product.sds_section2_list
                ],
                "sds_section3": {
                    "id": product.sds_section3.id,
                    "sds_id": product.sds_section3.sds_id,
                    "sds_product_id": product.sds_section3.sds_product_id,
                    "composition_id": 100,
                    "material_list": [
                        {
                            "id": material.id,
                            "sds_id": material.sds_id,
                            "sds_section3_id": material.sds_section3_id,
                            "material_name": f"生石灰0{i}",
                            "concentration": f"0{i}%",
                            "encs_number": f"190{i}",
                            "ishl_number": f"190{i}",
                            "is_stated": True,
                            "concentration_inequality_sign": 9,
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": cas.id,
                                    "sds_id": cas.sds_id,
                                    "sds_section3_material_id": cas.sds_section3_material_id,
                                    "cas_number": f"12-00-0{j}",
                                    "deleted_at": None,
                                }
                                for j, cas in enumerate(material.cas_list)
                            ],
                        }
                        for i, material in enumerate(product.sds_section3.material_list)
                    ],
                },
                "sds_section8_acgih_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category_id": 200 + j,
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_acgih_id": material.sds_section8_acgih_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_acgih_material_id": cas.sds_section8_acgih_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_acgih_list)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category_user_id": 200 + j,
                        "category_term_id": 200 + j,
                        "category_dust_route_id": 200 + j,
                        "category_measurement_id": 200 + j,
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "その他",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_dnel_dmel_id": material.sds_section8_dnel_dmel_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_dnel_dmel_material_id": cas.sds_section8_dnel_dmel_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_dnel_dmel_list)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category_concentration_id": 200 + j,
                        "category_dust_id": 200 + j,
                        "category_dust_respirable_id": 200 + j,
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_jsoh_id": material.sds_section8_jsoh_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_jsoh_material_id": cas.sds_section8_jsoh_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_jsoh_list)
                ],
                "sds_section9_list": [
                    {
                        "id": section9.id,
                        "sds_id": section9.sds_id,
                        "sds_product_id": product.id,
                        "condition": f"粉末0{i}",
                        "flash_point": f"120{i}℃",
                        "physical_condition": f"粉末0{i}",
                        "form": f"粉末0{i}",
                        "measurement_method": f"COC0{i}",
                        "deleted_at": None,
                    }
                    for i, section9 in enumerate(product.sds_section9_list)
                ],
                "sds_section9_flash_point_list": [
                    {
                        "id": flash_point.id,
                        "sds_id": flash_point.sds_id,
                        "sds_product_id": flash_point.sds_product_id,
                        "flash_point": f"{i}",
                        "unit_id": 100,
                        "flash_point_min": i,
                        "flash_point_max": i,
                        "flash_point_inequality_sign": i,
                        "measurement_method": f"{i}",
                    }
                    for i, flash_point in enumerate(product.sds_section9_flash_point_list)
                ],
                "sds_section9_boiling_point_list": [
                    {
                        "id": boiling_point.id,
                        "sds_id": boiling_point.sds_id,
                        "sds_product_id": boiling_point.sds_product_id,
                        "boiling_point": f"{i}",
                        "unit_id": 100,
                        "boiling_point_min": i,
                        "boiling_point_max": i,
                        "boiling_point_inequality_sign": i,
                        "measurement_method": f"{i}",
                    }
                    for i, boiling_point in enumerate(product.sds_section9_boiling_point_list)
                ],
                "sds_section15_list": [
                    {
                        "id": section15.id,
                        "sds_id": section15.sds_id,
                        "sds_product_id": product.id,
                        "law_id": 100000000,
                        "regulation1_id": 200000000,
                        "regulation2_id": 200000000,
                        "regulation3_id": 200000000,
                        "regulation4_id": 200000000,
                        "regulation5_id": 200000000,
                        "applicable": True,
                        "text": "",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section15_id": material.sds_section15_id,
                                "material_name": f"生石灰0{j}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section15_material_id": cas.sds_section15_material_id,
                                        "cas_number": f"{k}{k}{k}-{k}{k}{k}-{k}{k}{k}",
                                        "deleted_at": None,
                                    }
                                    for k, cas in enumerate(material.cas_list)
                                ],
                            }
                            for j, material in enumerate(section15.material_list)
                        ],
                    }
                    for i, section15 in enumerate(product.sds_section15_list)
                ],
            }
            for product in sds.sds_products
        ],
    }

    db.commit()

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/{sds_uuid}",  # noqa
        json=data,
        headers={"Authorization": f"Bearer {access_token}"},
    )

    assert r.status_code == expected_status
    if expected_status != status.HTTP_200_OK:
        return
    del sds
    sds = crud.sds.get_sds(
        db=db,
        uuid=sds_uuid,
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
    )  # noqa: F841

    assert sds.id == sds.id
    assert sds.uuid == sds.uuid
    assert sds.name == sds.name
    assert sds.replaced_name == sds.replaced_name
    assert sds.timestamp == sds.timestamp
    assert sds.company_id == sds.company_id
    assert sds.updated_by == user_uuid
    assert sds.published_at.strftime("%Y-%m-%d") == datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.revised_at.strftime("%Y-%m-%d") == datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.note == data["note"]
    assert sds.admin_note == "管理者用メモ"
    assert sds.deleted_at is None

    assert sds.status_id == data["status_id"]

    assert len(sds.sds_section8_list) == 1
    for section8 in sds.sds_section8_list:
        assert section8.skin_protection == "あり"

    assert len(sds.sds_products) == 1
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.id == data["products"][i]["id"]
        assert product.name == f"乾燥剤{i}"

        assert len(product.sds_section1_importers) == 1
        product.sds_section1_importers.sort(key=lambda x: x.name)
        for j, importer in enumerate(product.sds_section1_importers):
            assert importer.id == data["products"][i]["sds_section1_importers"][j]["id"]
            assert importer.name == f"山下多商事株式会社{i}{j}"
            assert importer.address == f"東京都千代田区中央1-1-{i}{j}"
            assert importer.phone == f"0122300001{i}{j}"
            assert importer.email == f"{i}@example.com"

        assert len(product.sds_section1_manufacturers) == 1
        product.sds_section1_manufacturers.sort(key=lambda x: x.name)
        for j, manufacturer in enumerate(product.sds_section1_manufacturers):
            assert manufacturer.id == data["products"][i]["sds_section1_manufacturers"][j]["id"]
            assert manufacturer.name == f"山下工業株式会社{i}{j}"
            assert manufacturer.address == f"千葉県千葉市西区1-22-{i}{j}"
            assert manufacturer.phone == f"0120111222{i}{j}"
            assert manufacturer.email == f"{i}@example.com"

        product.sds_section2_list.sort(key=lambda x: x.item_id)
        for j, section2 in enumerate(product.sds_section2_list):
            assert section2.item_id == Section2GHSItemId.EXPLOSIVES + 1000 * j
            assert section2.category_id == Section2GHSCategoryId.NOT_CATEGORIZABLE
            section2.sds_section2_hazard_list.sort(key=lambda x: x.hazard_id)
            if section2.item_id in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]:
                assert len(section2.sds_section2_hazard_list) == 5
                for k, hazard in enumerate(section2.sds_section2_hazard_list):
                    assert hazard.hazard_id == 2000000 + section2.item_id + k
            else:
                assert len(section2.sds_section2_hazard_list) == 0

        assert len(product.sds_section3.material_list) == 1
        product.sds_section3.material_list.sort(key=lambda x: x.material_name)
        for j, section3 in enumerate(product.sds_section3.material_list):
            assert section3.id == data["products"][i]["sds_section3"]["material_list"][j]["id"]
            assert section3.material_name == f"生石灰{i}{j}"  # noqa
            assert section3.concentration == f"{i}{j}%"
            assert section3.encs_number == f"19{i}{j}"
            assert section3.ishl_number == f"19{i}{j}"
            assert section3.concentration_inequality_sign == 9
            assert section3.concentration_unit == "%"
            assert section3.concentration_min == 9.5
            assert section3.concentration_max == 80.5

            assert len(section3.cas_list) == 1
            section3.cas_list.sort(key=lambda x: x.cas_number)
            for k, cas in enumerate(section3.cas_list):
                assert cas.cas_number == f"12-{i}{j}-{j}{k}"

        assert len(product.sds_section8_acgih_list) == 1
        for j, section8 in enumerate(product.sds_section8_acgih_list):
            assert (
                section8.id == data["products"][i]["sds_section8_acgih_list"][j]["id"]
            )
            assert section8.category_id == 200 + j
            assert section8.concentration == j
            assert section8.concentration_note == f"{j}"
            assert section8.concentration_unit == f"{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{j}"
            assert section8.amount_unit == f"{j}"
            assert section8.other == "メモ"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section8_dnel_dmel_list) == 1
        for j, section8 in enumerate(product.sds_section8_dnel_dmel_list):
            assert section8.category_user_id == 200 + j
            assert section8.category_term_id == 200 + j
            assert section8.category_dust_route_id == 200 + j
            assert section8.category_measurement_id == 200 + j
            assert section8.concentration == j
            assert section8.concentration_note == f"{j}"
            assert section8.concentration_unit == f"{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{j}"
            assert section8.amount_unit == f"{j}"
            assert section8.other == "その他"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section8_jsoh_list) == 1
        for j, section8 in enumerate(product.sds_section8_jsoh_list):
            assert section8.id == data["products"][i]["sds_section8_jsoh_list"][j]["id"]
            assert section8.category_concentration_id == 200 + j
            assert section8.category_dust_id == 200 + j
            assert section8.category_dust_respirable_id == 200 + j
            assert section8.concentration == j
            assert section8.concentration_note == f"{j}"
            assert section8.concentration_unit == f"{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{j}"
            assert section8.amount_unit == f"{j}"
            assert section8.other == "メモ"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section9_list) == 2
        product.sds_section9_list.sort(key=lambda x: x.condition)
        for j, section9 in enumerate(product.sds_section9_list):
            assert section9.id == data["products"][i]["sds_section9_list"][j]["id"]
            assert section9.condition == f"粉末{i}{j}"
            assert section9.flash_point == f"12{i}{j}℃"
            assert section9.physical_condition == f"粉末{i}{j}"
            assert section9.form == f"粉末{i}{j}"
            assert section9.measurement_method == f"COC{i}{j}"
        assert len(product.sds_section9_flash_point_list) == 3
        product.sds_section9_flash_point_list.sort(key=lambda x: x.id)
        for j, flash_point in enumerate(product.sds_section9_flash_point_list):
            assert flash_point.flash_point == f"{j}"
            assert flash_point.unit_id == 100
            assert flash_point.flash_point_min == j
            assert flash_point.flash_point_max == j
            assert flash_point.flash_point_inequality_sign == j
            assert flash_point.measurement_method == f"{j}"

        assert len(product.sds_section15_list) == 1
        for j, section15 in enumerate(product.sds_section15_list):
            assert section15.id == data["products"][i]["sds_section15_list"][j]["id"]
            assert section15.law_id == 100000000
            assert section15.regulation1_id == 200000000
            assert section15.regulation2_id == 200000000
            assert section15.regulation3_id == 200000000
            assert section15.regulation4_id == 200000000
            assert section15.regulation5_id == 200000000
            assert section15.applicable == True
            assert section15.text == ""
            for k, material in enumerate(section15.material_list):
                assert material.material_name in ["生石灰00", "生石灰01"]
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "000-000-000"
    assert sds.sds_section14.un_number == "1294|1295"
    assert sds.sds_section14.id == data["sds_section14"]["id"]


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_update_company_sds_fail_with_other_company_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    create_other_company_sds_assort_done,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "name": create_sds_assort.replaced_name,
        "note": "test",
        "status_id": StatusId.FIRST_CHECK_DONE,
        "product_name": "商品名",
        "published_at": datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": create_sds_assort.sds_section14.id,
            "sds_id": create_sds_assort.sds_section14.sds_id,
            "un_number": "1294|1295",
        },
        "updated_by": create_user.uuid,
        "sds_section8_list": [
            {
                "id": section8.id,
                "sds_id": section8.sds_id,
                "skin_protection": "あり",
                "deleted_at": None,
            }
            for section8 in create_sds_assort.sds_section8_list
        ],
        "products": [
            {
                "id": product.id,
                "sds_id": product.sds_id,
                "name": "乾燥剤0",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": importer.id,
                        "sds_id": importer.sds_id,
                        "sds_product_id": product.id,
                        "name": f"山下多商事株式会社0{i}",
                        "phone": f"01223000010{i}",
                        "address": f"東京都千代田区中央1-1-0{i}",
                        "email": f"{i}@example.com",
                        "deleted_at": None,
                    }
                    for i, importer in enumerate(product.sds_section1_importers)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": manufacturer.id,
                        "sds_id": manufacturer.sds_id,
                        "sds_product_id": product.id,
                        "name": f"山下工業株式会社0{i}",
                        "phone": f"01201112220{i}",
                        "address": f"千葉県千葉市西区1-22-0{i}",
                        "email": f"{i}@example.com",
                        "deleted_at": None,
                    }
                    for i, manufacturer in enumerate(product.sds_section1_manufacturers)
                ],
                "sds_section2_label": {
                    "id": product.sds_section2_label.id,
                    "sds_id": product.sds_section2_label.sds_id,
                    "sds_product_id": product.id,
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                    "deleted_at": None,
                },
                "sds_section2_list": [
                    {
                        "id": section2.id,
                        "sds_id": section2.sds_id,
                        "sds_product_id": section2.sds_product_id,
                        "deleted_at": None,
                        "item_id": section2.item_id,
                        "category_id": 9999999,
                        "sds_section2_hazard_list": [
                            {
                                "id": 0,
                                "sds_id": section2.sds_id,
                                "sds_section2_id": 0,
                                "hazard_id": 2000000 + section2.item_id + k,
                            }
                            for k in range(5) if section2.item_id in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    }
                    for section2 in product.sds_section2_list
                ],
                "sds_section3": {
                    "id": product.sds_section3.id,
                    "sds_id": product.sds_section3.sds_id,
                    "sds_product_id": product.sds_section3.sds_product_id,
                    "composition_id": 100,
                    "material_list": [
                        {
                            "id": material.id,
                            "sds_id": material.sds_id,
                            "sds_section3_id": material.sds_section3_id,
                            "material_name": f"生石灰0{i}",
                            "concentration": f"0{i}%",
                            "encs_number": f"190{i}",
                            "ishl_number": f"190{i}",
                            "concentration_inequality_sign": 9,
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": cas.id,
                                    "sds_id": cas.sds_id,
                                    "sds_section3_material_id": cas.sds_section3_material_id,
                                    "cas_number": f"12-00-0{j}",
                                    "deleted_at": None,
                                }
                                for j, cas in enumerate(material.cas_list)
                            ],
                        }
                        for i, material in enumerate(product.sds_section3.material_list)
                    ],
                },
                "sds_section8_acgih_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category_id": 200 + j,
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_acgih_id": material.sds_section8_acgih_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_acgih_material_id": cas.sds_section8_acgih_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_acgih_list)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category_user_id": 200 + j,
                        "category_term_id": 200 + j,
                        "category_dust_route_id": 200 + j,
                        "category_measurement_id": 200 + j,
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "その他",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_dnel_dmel_id": material.sds_section8_dnel_dmel_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_dnel_dmel_material_id": cas.sds_section8_dnel_dmel_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_dnel_dmel_list)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category_concentration_id": 200 + j,
                        "category_dust_id": 200 + j,
                        "category_dust_respirable_id": 200 + j,
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_jsoh_id": material.sds_section8_jsoh_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_jsoh_material_id": cas.sds_section8_jsoh_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_jsoh_list)
                ],
                "sds_section9_list": [
                    {
                        "id": section9.id,
                        "sds_id": section9.sds_id,
                        "sds_product_id": product.id,
                        "condition": f"粉末0{i}",
                        "flash_point": f"120{i}℃",
                        "physical_condition": f"粉末0{i}",
                        "form": f"粉末0{i}",
                        "measurement_method": f"COC0{i}",
                        "deleted_at": None,
                    }
                    for i, section9 in enumerate(product.sds_section9_list)
                ],
                "sds_section9_flash_point_list": [
                    {
                        "id": flash_point.id,
                        "sds_id": flash_point.sds_id,
                        "sds_product_id": flash_point.sds_product_id,
                        "flash_point": f"{i}",
                        "unit_id": 100,
                        "flash_point_min": i,
                        "flash_point_max": i,
                        "flash_point_inequality_sign": i,
                        "measurement_method": f"{i}",
                    }
                    for i, flash_point in enumerate(product.sds_section9_flash_point_list)
                ],
                "sds_section9_boiling_point_list": [
                    {
                        "id": boiling_point.id,
                        "sds_id": boiling_point.sds_id,
                        "sds_product_id": boiling_point.sds_product_id,
                        "boiling_point": f"{i}",
                        "unit_id": 100,
                        "boiling_point_min": i,
                        "boiling_point_max": i,
                        "boiling_point_inequality_sign": i,
                        "measurement_method": f"{i}",
                    }
                    for i, boiling_point in enumerate(product.sds_section9_boiling_point_list)
                ],
                "sds_section15_list": [
                    {
                        "id": section15.id,
                        "sds_id": section15.sds_id,
                        "sds_product_id": product.id,
                        "law_id": 100000000,
                        "regulation1_id": 200000000,
                        "regulation2_id": 200000000,
                        "regulation3_id": 200000000,
                        "regulation4_id": 200000000,
                        "regulation5_id": 200000000,
                        "deleted_at": None,
                        "applicable": True,
                        "text": "",
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section15_id": material.sds_section15_id,
                                "material_name": f"生石灰0{j}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section15_material_id": cas.sds_section15_material_id,
                                        "cas_number": f"{k}{k}{k}-{k}{k}{k}-{k}{k}{k}",
                                        "deleted_at": None,
                                    }
                                    for k, cas in enumerate(material.cas_list)
                                ],
                            }
                            for j, material in enumerate(section15.material_list)
                        ],
                    }
                    for i, section15 in enumerate(product.sds_section15_list)
                ],
            }
            for product in create_sds_assort.sds_products
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/{create_sds_assort.uuid}",  # noqa
        json=data,
        headers=other_company_user_token_headers,
    )

    assert r.status_code == 403

@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_EDITOR, status.HTTP_400_BAD_REQUEST),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK),
    ]
)
def test_update_company_sds_with_other_department(
    client: TestClient,
    teardown_before_test,
    role_id,
    expected_status,
    db: Session,
    teardown,
):
    company = create_company_v2(db=db)
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id,
    )
    sds = create_sds_v2(db=db, company=company, user=user_info["user"])
    other_department = create_department_v2(db=db, company_id=company.uuid, name="他部署")

    data = {
        "name": sds.name,
        "department_id_list": [other_department.uuid],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses/{sds.uuid}",
        json=data,
        headers=user_info["token_headers"],
    )
    assert r.status_code == expected_status


def test_get_company_sds_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/{create_sds_assort.uuid}",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200

    assert response["sds"]["name"] == create_sds_assort.name
    assert response["sds"]["timestamp"] == create_sds_assort.timestamp
    assert response["sds"]["company_id"] == create_sds_assort.company_id
    assert response["sds"][
        "published_at"
    ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
    assert response["sds"][
        "revised_at"
    ] == create_sds_assort.revised_at.strftime("%Y-%m-%d")
    assert response["sds"]["uuid"] == create_sds_assort.uuid
    assert response["sds"]["updated_by"] == create_sds_assort.updated_by
    assert response["sds"]["status_id"] == create_sds_assort.status_id
    assert response["sds"]["note"] == create_sds_assort.note
    assert response["sds"]["admin_note"] == "管理者用メモ"

    assert len(response["sds"]["assistant_logs"]) == 0
    assert len(response["sds"]["sds_section8_list"]) == 1
    for section8 in response["sds"]["sds_section8_list"]:
        assert section8["skin_protection"] == "あり"
    assert len(response["sds"]["sds_products"]) == 1
    for product in response["sds"]["sds_products"]:
        assert len(product["sds_section8_jsoh_list"]) == 1

        product["sds_section2_list"].sort(key=lambda x: x["item_id"])
        for j, section2 in enumerate(product["sds_section2_list"]):
            assert section2["item_id"] == Section2GHSItemId.EXPLOSIVES + 1000 * j
            assert section2["category_id"] == Section2GHSCategoryId.EXPLOSIVES_UNSTABLE_EXPLOSIVE + 1000 * j

        for section3 in product["sds_section3"]["material_list"]:
            assert section3["concentration_inequality_sign"] == 9
            assert section3["concentration_unit"] == "%"
            assert section3["concentration_min"] == 2.5
            assert section3["concentration_max"] == 90.5

        for j, section8 in enumerate(product["sds_section8_jsoh_list"]):
            assert section8["category_concentration_id"] == 200 + j
            assert section8["category_dust_id"] == 200 + j
            assert section8["category_dust_respirable_id"] == 200 + j
            assert section8["concentration"] == 200
            assert section8["concentration_note"] == "許容濃度の記載あり"
            assert section8["concentration_unit"] == "ppm"
            assert section8["amount"] == 20
            assert section8["amount_note"] == "許容濃度の記載あり"
            assert section8["amount_unit"] == "mg/m3"
            assert section8["other"] == "コメント"
        assert len(product["sds_section8_dnel_dmel_list"]) == 1
        for j, section8 in enumerate(product["sds_section8_dnel_dmel_list"]):
            assert section8["category_user_id"] == 200 + j
            assert section8["category_term_id"] == 200 + j
            assert section8["category_dust_route_id"] == 200 + j
            assert section8["category_measurement_id"] == 200 + j
            assert section8["concentration"] == 200
            assert section8["concentration_note"] == "許容濃度の記載あり"
            assert section8["concentration_unit"] == "ppm"
            assert section8["amount"] == 20
            assert section8["amount_note"] == "許容濃度の記載あり"
            assert section8["amount_unit"] == "mg/m3"
            assert section8["other"] == "その他"
        assert len(product["sds_section8_acgih_list"]) == 1
        for j, section8 in enumerate(product["sds_section8_acgih_list"]):
            assert section8["category_id"] == 200 + j
            assert section8["concentration"] == 200
            assert section8["concentration_note"] == "許容濃度の記載あり"
            assert section8["concentration_unit"] == "ppm"
            assert section8["amount"] == 20
            assert section8["amount_note"] == "許容濃度の記載あり"
            assert section8["amount_unit"] == "mg/m3"
            assert section8["other"] == "コメント"
        assert len(product["sds_section9_flash_point_list"]) == 3
        product["sds_section9_flash_point_list"].sort(key=lambda x: x["id"])
        for k, flash_point in enumerate(product["sds_section9_flash_point_list"]):
            assert flash_point["flash_point"] == f"{k}"
            assert flash_point["unit_id"] == 100
            assert flash_point["flash_point_min"] == k
            assert flash_point["flash_point_max"] == k
            assert flash_point["flash_point_inequality_sign"] == k
            assert flash_point["measurement_method"] == f"{k}"

        for i, section15 in enumerate(product["sds_section15_list"]):
            assert section15["law_id"] == 100000000
            assert section15["regulation1_id"] == 200000000
            assert section15["regulation2_id"] == 200000000
            assert section15["regulation3_id"] == 200000000
            assert section15["regulation4_id"] == 200000000
            assert section15["regulation5_id"] == 200000000
            assert section15["applicable"] is True
            assert section15["text"] == "AI入力"

    assert response["sds"]["sds_section14"]["un_number"] == "1294"


def test_get_company_sds_fail_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/{create_sds_assort.uuid}",  # noqa
        headers=other_company_user_token_headers,
    )

    assert r.status_code == 403


def test_get_company_sds_fail_from_other_company_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_other_company.uuid}/sdses/{create_sds_assort.uuid}",  # noqa
        headers=other_company_user_token_headers,
    )

    assert r.status_code == 400


def test_get_company_whitelist_ips(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_whitelist_ip,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    normal_user_token_headers["X-Forwarded-For"] = "127.0.0.1"
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/whitelist_ips",
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200

    response = r.json()

    assert response[0]["ip_address"] == create_whitelist_ip.ip_address


def test_get_company_whitelist_ips_fail(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_whitelist_ip,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    normal_user_token_headers["fastly-client-ip"] = "192.168.0.1"
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/whitelist_ips",
        headers=normal_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "request_ip_address", "exist_ip_address", "create_ip_address", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, "1.1.1.1", "1.1.1.1", "127.0.0.1", status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, "1.1.1.1", "1.1.1.1", "1.1.1.1", status.HTTP_400_BAD_REQUEST, id="fail_with_duplication"),
      pytest.param(RoleId.USER_EDITOR, "1.1.1.1", "1.1.1.1", "127.0.0.1", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, "1.1.1.1", "1.1.1.1", "127.0.0.1", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, "1.1.1.1", "1.1.1.1", "127.0.0.1", status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, "1.1.1.1", "1.1.1.1", "127.0.0.1", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, "1.1.1.1", "1.1.1.1", "127.0.0.1", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, "1.1.1.1", "1.1.1.1", "127.0.0.1", status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_create_company_whitelist_ip(
    client: TestClient,
    teardown_before_test,
    role_id,
    request_ip_address,
    exist_ip_address,
    create_ip_address,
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

    whitelist_ip_in = schemas.WhitelistIpCreate(
        company_id=company_uuid,
        ip_address=exist_ip_address,
        name="自宅用"
    )
    crud.whitelist_ip.create(
        db=db,
        obj_in=whitelist_ip_in,
    )

    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/whitelist_ips",
        json={"ip_address": create_ip_address},
        headers={
            "Authorization": f"Bearer {access_token}",
            "X-Forwarded-For": request_ip_address,
        },
    )
    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        created_whitelist_ip = r.json()
        whitelist_ip = crud.whitelist_ip.get_by_company_id_and_ip_address(
            db=db,
            company_id=company_uuid,
            ip_address=created_whitelist_ip["ip_address"],
        )
        assert whitelist_ip
        assert whitelist_ip.ip_address == created_whitelist_ip["ip_address"]
        assert whitelist_ip.company_id == company_uuid


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "request_ip_address", "exist_ip_address", "delete_ip_address", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, "1.1.1.1", "1.1.1.1", "1.1.1.1", status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, "1.1.1.1", "1.1.1.1", "1.1.1.1", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, "1.1.1.1", "1.1.1.1", "1.1.1.1", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, "1.1.1.1", "1.1.1.1", "1.1.1.1", status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, "1.1.1.1", "1.1.1.1", "1.1.1.1", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, "1.1.1.1", "1.1.1.1", "1.1.1.1", status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, "1.1.1.1", "1.1.1.1", "1.1.1.1", status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_delete_company_whitelist_ip(
    client: TestClient,
    teardown_before_test,
    role_id,
    request_ip_address,
    exist_ip_address,
    delete_ip_address,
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

    whitelist_ip_in = schemas.WhitelistIpCreate(
        company_id=company_uuid,
        ip_address=exist_ip_address,
        name="自宅用"
    )
    crud.whitelist_ip.create(
        db=db,
        obj_in=whitelist_ip_in,
    )

    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/whitelist_ips/{delete_ip_address}",
        headers={
            "Authorization": f"Bearer {access_token}",
            "X-Forwarded-For": request_ip_address,
        },
    )
    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        whitelist_ip = crud.whitelist_ip.get_by_company_id_and_ip_address(
            db=db, company_id=company_uuid, ip_address=delete_ip_address
        )
        assert whitelist_ip is None


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_get_company_sds_export(
    client: TestClient,
    teardown_before_test,
    role_id,
    expected_status,
    db: Session,
    teardown,
    mocker,
) -> None:
    # backgrount_tasksのmock
    mocker.patch(
        "fastapi.BackgroundTasks.add_task",
        return_value="",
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
        department="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/sdses/export?export_type=normal",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
    )
    assert r.status_code == expected_status

@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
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
        first_name="",
        last_name="",
        middle_name="",
        email=user_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=create_company.uuid,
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
        tag = crud.tag.get_by_name(db=db, name=data["name"], company_id=create_company.uuid)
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
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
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

    db.flush()
    data = schemas.tag.TagCreate(
        company_id = str(create_company.uuid),
        name = str(customer_company_other_tag_name),
        color = 0
    )

    tag = crud.tag.create(db=db, obj_in=data)
    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )

    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/tags/{tag.id}",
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
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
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

    db.flush()
    data = schemas.tag.TagCreate(
        company_id = str(create_company.uuid),
        name = str(customer_company_other_tag_name),
        color = 0,
    )

    tag = crud.tag.create(db=db, obj_in=data)
    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/tags/{tag.id}",
        headers={"Authorization": f"Bearer {access_token}"},
        json = data.dict(),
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
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_get_company_sds_create_simple_export(
    client: TestClient,
    teardown_before_test,
    role_id,
    expected_status,
    db: Session,
    teardown,
    mocker,
) -> None:
    # backgrount_tasksのmock
    mocker.patch(
        "fastapi.BackgroundTasks.add_task",
        return_value="",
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
        department="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company_uuid}/sdses/export?export_type=simple&character_code=utf-8",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
    )
    assert r.status_code == expected_status
