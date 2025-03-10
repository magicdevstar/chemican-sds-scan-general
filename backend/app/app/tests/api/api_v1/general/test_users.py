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
def test_update_user_me_validation_error(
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
    user_info = create_user_v2(db=db, client=client, company_id=company.uuid)

    data = {
        "first_name": first_name,
        "last_name": last_name,
        "middle_name": middle_name,
        "phone": phone,
        "position": position,
        "departments": [],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/users/me", headers=user_info["token_headers"], json=data
    )
    assert r.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_get_user_language(client: TestClient, normal_user_token_headers: dict) -> None:
    """Test getting user language preference."""
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/users/me/language",
        headers=normal_user_token_headers,
    )
    response = r.json()
    assert r.status_code == 200
    assert "language_code" in response
    assert "allowed_values" in response
    assert response["allowed_values"] == ['ja-JP', 'en-US']


@pytest.mark.parametrize("language_code", ['ja-JP', 'en-US'])
def test_update_user_language(
    client: TestClient, normal_user_token_headers: dict, language_code: str
) -> None:
    """Test updating user language preference."""
    data = {"language_code": language_code}
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/users/me/language",
        headers=normal_user_token_headers,
        json=data,
    )
    response = r.json()
    assert r.status_code == 200
    assert response["language_code"] == language_code
    assert response["allowed_values"] == ['ja-JP', 'en-US']

    # Verify the change persisted
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/users/me/language",
        headers=normal_user_token_headers,
    )
    response = r.json()
    assert r.status_code == 200
    assert response["language_code"] == language_code


def test_update_user_language_invalid(
    client: TestClient,
    normal_user_token_headers: dict,
) -> None:
    """Test updating user language with invalid value."""
    data = {"language_code": "invalid"}
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/users/me/language",
        headers=normal_user_token_headers,
        json=data,
    )
    assert r.status_code == 422
