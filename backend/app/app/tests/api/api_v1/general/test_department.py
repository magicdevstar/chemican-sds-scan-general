from app.core.config import settings
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud


def test_create_department(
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
        data={"name": "テスト部"},
        headers=normal_user_token_headers,
    )

    created_department = crud.department.get_by_uuid(db, uuid=r.json()["uuid"], company_id=create_company.uuid)

    assert r.status_code == 200
    assert created_department.uuid == r.json()["uuid"]
    assert created_department.name == "テスト部"
    assert created_department.company_id == create_company.uuid


def test_update_department(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_departments,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    print(create_departments)
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/departments/{create_departments[0].uuid}",  # noqa
        data={"name": "あああああ部"},
        headers=normal_user_token_headers,
    )

    updated_department = crud.department.get_by_uuid(db, uuid=r.json()["uuid"], company_id=create_company.uuid)

    assert r.status_code == 200
    assert updated_department.uuid == r.json()["uuid"]
    assert updated_department.name == "あああああ部"


def test_delete_department(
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
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/departments/{create_departments[0].uuid}",  # noqa
        headers=normal_user_token_headers,
    )

    deleted_department = crud.department.get_by_uuid(db, department_id=create_departments[0].uuid, company_id=create_company.uuid)

    assert r.status_code == 200
    assert deleted_department is None
