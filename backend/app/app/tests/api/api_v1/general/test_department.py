from app.core.config import settings
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud


def test_succeed_create_department(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/departments",  # noqa
        json={"name": "テスト部"},
        headers=normal_user_token_headers,
    )

    created_department = crud.department.get_by_uuid(db, department_id=r.json()["uuid"], company_id=create_company.uuid)

    assert r.status_code == 200
    assert created_department.uuid == r.json()["uuid"]
    assert created_department.name == "テスト部"
    assert created_department.company_id == create_company.uuid


def test_fail_create_department(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_departments,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    # If the name is empty, it should return 400
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/departments",
        json={"name": ""},
        headers=normal_user_token_headers,
    )
    assert r.status_code == 400

    # If the name is already used, it should return 400
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/departments",
        json={"name": "第一テスト部"},
        headers=normal_user_token_headers,
    )
    assert r.status_code == 400


def test_succeed_update_department(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_departments,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/departments/{create_departments[0].uuid}",
        json={"name": "あああああ部"},
        headers=normal_user_token_headers,
    )

    updated_department = crud.department.get_by_uuid(db, department_id=r.json()["uuid"], company_id=create_company.uuid)

    assert r.status_code == 200
    assert updated_department.uuid == r.json()["uuid"]
    assert updated_department.name == "あああああ部"


def test_fail_update_department(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_departments,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    # If the name is empty, it should return 400
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/departments/{create_departments[0].uuid}",
        json={"name": ""},
        headers=normal_user_token_headers,
    )
    assert r.status_code == 400

    # If the name is already used, it should return 400
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/departments/{create_departments[0].uuid}",
        json={"name": "第二テスト部"},
        headers=normal_user_token_headers,
    )
    assert r.status_code == 400


def test_succeed_delete_department(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_departments,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/departments/{create_departments[0].uuid}",
        headers=normal_user_token_headers,
    )

    deleted_department = crud.department.get_by_uuid(db, department_id=create_departments[0].uuid, company_id=create_company.uuid)

    assert r.status_code == 200
    assert deleted_department is None


def test_fail_delete_department(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_departments,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    # If the department is not found, it should return 404
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/departments/aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa",
        headers=normal_user_token_headers,
    )
    assert r.status_code == 400
