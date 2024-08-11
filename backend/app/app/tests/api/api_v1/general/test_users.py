from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
import pytest

from app.constant.enum import RoleId
from app.core.config import settings
from app.tests.constant.seed import customer_company_user_email
from app.tests.utils.company import create_company_v2, create_user_v2


def test_get_users_normal_user_me(
    client: TestClient,
    teardown_before_test,
    create_superuser,
    normal_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/users/me", headers=normal_user_token_headers
    )
    current_user = r.json()
    assert current_user
    assert current_user["is_active"] is True
    assert current_user["role_id"] == RoleId.USER_VIEWER
    assert current_user["email"] == customer_company_user_email


@pytest.mark.parametrize(
    ["email", "first_name", "last_name", "middle_name"],
    [
      pytest.param("example@example.com", "", "last", "middle"),
      pytest.param("example", "fir,st", "last", "middle"),
      pytest.param("example@example.com", "first", "", "middle"),
      pytest.param("example@example.com", "first", "la,st", "middle"),
      pytest.param("example@example.com", "first", "last", "mid,dle"),
    ],
)
def test_update_user_me_validation_error(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    email,
    first_name,
    last_name,
    middle_name,
):
    company = create_company_v2(db=db)
    user_info = create_user_v2(db=db, client=client, company_id=company.uuid)

    data = {
        "first_name": first_name,
        "last_name": last_name,
        "middle_name": middle_name,
        "email": email,
        "password": "11AAaa!!",
        "phone": user_info["user"].phone,
        "position": user_info["user"].position,
        "departments": [],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/users/me", headers=user_info["token_headers"], json=data
    )
    assert r.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
