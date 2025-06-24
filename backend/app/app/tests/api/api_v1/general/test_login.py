import datetime
import os
import time
from typing import Dict

from app import crud
from app.core.config import settings
from app.tests.constant.seed import customer_company_user_email

from fastapi import status
from fastapi.testclient import TestClient
from jose import jwt
import pytest
from sqlalchemy.orm import Session


def test_activation_remind_email_success_with_unactivated_user(
    client: TestClient,
    db: Session,
    teardown_before_test,
    create_halfways_unactivated_user,
    mock_send_email,
    teardown,
) -> None:
    access_payload = {
        "token_type": "access_token",
        "project": os.environ["PROJECT_NAME"], 
    }
    access_token = jwt.encode(
        access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
    )

    response = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/activation/reminder",
        headers={"Authorization": f"Bearer {access_token}"}
    )

    assert response.status_code == 200
    assert response.json()["data"] == "1件のメールを送信しました"


def test_activation_remind_email_fail_with_not_authrize(
    client: TestClient,
    db: Session,
    teardown_before_test,
    create_halfways_unactivated_user,
    teardown,
) -> None:
    access_payload = {
        "token_type": "access_token",
        "project": "INVALID_PROJECT_NAME",
    }
    access_token = jwt.encode(
        access_payload, "INVALID_SECRET", algorithm="HS256"
    )

    response = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/activation/reminder",
        headers={"Authorization": f"Bearer {access_token}"}
    )

    assert response.status_code == 401
    assert response.json()["data"] == "トークン不一致です"


def test_delete_expired_unactivated_users_success(
    client: TestClient,
    db: Session,
    teardown_before_test,
    create_expired_unactivated_user,
    mock_send_email,
    teardown,
) -> None:
    access_payload = {
        "token_type": "access_token",
        "project": os.environ["PROJECT_NAME"], 
    }
    access_token = jwt.encode(
        access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
    )

    response = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/delete/expired_unactivated_users",
        headers={"Authorization": f"Bearer {access_token}"}
    )

    assert response.status_code == 200
    assert response.json()["data"] == "1件のユーザーを削除しました"

    users = crud.user.get_all(db=db)
    assert len(users) == 0


def test_delete_expired_unactivated_users_fail_with_not_authrize(
    client: TestClient,
    db: Session,
    teardown_before_test,
    create_expired_unactivated_user,
    mock_send_email,
    teardown,
) -> None:
    access_payload = {
        "token_type": "access_token",
        "project": "INVALID_PROJECT_NAME",
    }
    access_token = jwt.encode(
        access_payload, "INVALID_SECRET", algorithm="HS256"
    )

    response = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/delete/expired_unactivated_users",
        headers={"Authorization": f"Bearer {access_token}"}
    )

    assert response.status_code == 401
    assert response.json()["data"] == "トークン不一致です"


@pytest.mark.parametrize(
    ["status", "email"],
    [
        pytest.param(status.HTTP_200_OK, customer_company_user_email, id="success"),
        pytest.param(status.HTTP_400_BAD_REQUEST, "example@example.com", id="email is not found in DB"),
    ],
)
def test_regenerate_activation_email(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    status,
    email,
    mock_update_clerk_user_password_hash,
    mock_send_email,
    teardown,
) -> None:
    data = {
        "email": email,
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/activation/regeneration", json=data
    )

    assert r.status_code == status
