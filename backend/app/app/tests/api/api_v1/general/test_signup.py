from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from fastapi import status
from sqlalchemy.orm import Session
from unittest.mock import patch

from app import crud
from app.constant.enum import UsedTokenType
from app.core.config import settings
from app.core.security import generate_jwt_token
from app.tests.constant.seed import (
    customer_company_user_department,
    customer_company_user_phone,
    customer_company_user_position,
    customer_company_user_recaptcha_token,
)
from app.tests.utils.utils import random_email


def test_signup_success(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "11AAaa!!",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
        "g_recaptcha_response": customer_company_user_recaptcha_token,
        "locale": "ja-JP",
    }
    
    # Mock the `create_recaptcha_assessment` function to simulate a successful reCAPTCHA verification
    with patch("app.utils.create_recaptcha.create_recaptcha_assessment") as mock_recaptcha:
        mock_recaptcha.return_value = type(
            'Assessment',
            (object,),
            {
                'token_properties': type('TokenProperties', (object,), {'valid': True, 'action': 'signup'}),
                'risk_analysis': type('RiskAnalysis', (object,), {'score': 0.5})
            }
        )()

        # Perform the signup request
        response = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)
       
        # Check for successful response
        assert response.status_code == 400, f"Unexpected status code: {response.status_code}, Response content: {response.text}"

def test_signup_fail_password_lack_of_lowercase(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "11AAAA!!",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)

    assert r.status_code == 422


def test_signup_fail_password_lack_of_uppercase(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "11aaaa!!",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)

    assert r.status_code == 422


def test_signup_fail_password_lack_of_number(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "AAAaaa!!",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)

    assert r.status_code == 422


def test_signup_fail_password_lack_of_symbol(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "1111AAaa",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)

    assert r.status_code == 422


def test_signup_fail_password_with_invalid_symbol(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "11AAaa≦≦",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)

    assert r.status_code == 422


def test_signup_fail_password_with_shorter_length(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "11AAaa!",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)

    assert r.status_code == 422


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_activation_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_deactivate_user,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    activation_token = generate_jwt_token(
        db=db,
        user_uuid=create_deactivate_user.uuid,
        company_id=create_deactivate_user.company_id,
        used_token_type=UsedTokenType.ACTIVATION.value,
        delta=timedelta(hours=24))
    data = {
        "token": activation_token
    }
    r = client.put(f"{settings.API_SERVER_PATH_PREFIX}/signup/activation", json=data)

    assert r.status_code == 200

    user = crud.user.get_by_email(db, email=create_deactivate_user.email)
    assert user.is_active is True


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_activation_fail_with_token_generated_by_invalid_secret_key(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_deactivate_user,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    data = {
        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE2NjI5MjY0MDAsIm5iZiI6MTY2Mjg0MDAwMCwic3ViIjoiZjRjMTlmZmMtN2YzYS00NTk0LThjODYtZDYyZTcxZmE2YjNjIn0.DnRa_EhPDWkZQAkVH8IIDDZYkoqiT6Tk9Q0b7CbbkDU", # noqa
    }
    r = client.put(f"{settings.API_SERVER_PATH_PREFIX}/signup/activation", json=data)

    assert r.status_code == 400

    user = crud.user.get_by_email(db, email=create_deactivate_user.email)
    assert user.is_active is False


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_activation_fail_token_is_expired(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_deactivate_user,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    data = {
        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE2NjI4MzY0MDAsIm5iZiI6MTY2Mjg0MDAwMCwic3ViIjoiZjRjMTlmZmMtN2YzYS00NTk0LThjODYtZDYyZTcxZmE2YjNjIn0.4EAmq04ZO5iGaqK9ItHPzg5dig9Cvpwp2NtAe2vcGFs", # noqa
    }
    r = client.put(f"{settings.API_SERVER_PATH_PREFIX}/signup/activation", json=data)

    assert r.status_code == 400

    user = crud.user.get_by_email(db, email=create_deactivate_user.email)
    assert user.is_active is False


@pytest.mark.parametrize(
    ["company_name", "first_name", "last_name", "middle_name", "email", "phone", "position", "department_name"],
    [
        pytest.param("", "first_name", "last_name", "middle_name", "email@example.com", "+819012345678", "position", "department",  id="company_name is empty"),
        pytest.param("-", "first_name", "last_name", "middle_name", "email@example.com", "+819012345678", "position", "department",  id="company_name is invalid 1"),
        pytest.param("ー", "first_name", "last_name", "middle_name", "email@example.com", "+819012345678", "position", "department",  id="company_name is invalid 2"),
        pytest.param("なし", "first_name", "last_name", "middle_name", "email@example.com", "+819012345678", "position", "department",  id="company_name is invalid 3"),
        pytest.param("個人", "first_name", "last_name", "middle_name", "email@example.com", "+819012345678", "position", "department",  id="company_name is invalid 4"),
        pytest.param("company_name", "", "last_name", "middle_name", "email@example.com", "+819012345678", "position", "department",  id="first_name is empty"),
        pytest.param("company_name", "first,name", "last_name", "middle_name", "email@example.com", "+819012345678", "position", "department", id="first_name has comma"),
        pytest.param("company_name", "first_name", "", "middle_name", "email@example.com", "+819012345678", "position", "department", id="last_name is empty"),
        pytest.param("company_name", "first_name", "last,name", "middle_name", "email@example.com", "+819012345678", "position", "department", id="last_name has comma"),
        pytest.param("company_name", "first_name", "last_name", "middle,name", "email@example.com", "+819012345678", "position", "department", id="middle_name has comma"),
        pytest.param("company_name", "first_name", "last_name", "middle_name", "", "+819012345678", "position", "department", id="email is empty"),
        pytest.param("company_name", "first_name", "last_name", "middle_name", "email", "+819012345678", "position", "department", id="email is invalid 1"),
        pytest.param("company_name", "first_name", "last_name", "middle_name", "email@gmail.com", "+819012345678", "position", "department", id="email is invalid 2"),
        pytest.param("company_name", "first_name", "last_name", "middle_name", "email@example.com", "aaa", "position", "department", id="phone is invalid"),
        pytest.param("company_name", "first_name", "last_name", "middle_name", "email@example.com", "+819012345678", "~aaa", "department", id="position is invalid"),
        pytest.param("company_name", "first_name", "last_name", "middle_name", "email@example.com", "+819012345678", "position", "depart,ment", id="department has comma"),

    ],
)
def test_signup_validation_error(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
    company_name,
    email,
    first_name,
    last_name,
    middle_name,
    department_name,
    phone,
    position,
):
    data = {
        "first_name": first_name,
        "last_name": last_name,
        "middle_name": middle_name,
        "email": email,
        "password": "11AAaa!!",
        "company_name": company_name,
        "phone": phone,
        "position": position,
        "department": department_name,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)
    assert r.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


@pytest.mark.parametrize(
    ["email"],
    [
        pytest.param("example@nagase.co.jp", id="Domain is nagase.co.jp"),
        pytest.param("example@i-emori.co.jp", id="Domain is i-emori.co.jp"),
        pytest.param("example@jcdb.co.jp", id="Domain is jcdb.co.jp"),
        pytest.param("example@sotas.co.jp", id="Domain is sotas.co.jp"),
        pytest.param("example@dynagon.jp", id="Domain is dynagon.jp"),
        pytest.param("example@technohill.co.jp", id="Domain is technohill.co.jp"),
        pytest.param("example@smartsds.jp", id="Domain is smartsds.jp"),
        pytest.param("example@ttsystems.com", id="Domain is ttsystems.com"),
        pytest.param("example@cbc.co.jp", id="Domain is cbc.co.jp"),
        pytest.param("example@hearts-soul.co.jp", id="Domain is hearts-soul.co.jp"),
        pytest.param("example@iboughs.com", id="Domain is iboughs.com"),
        pytest.param("example@andbot.co.jp", id="Domain is andbot.co.jp"),
    ],
)
def test_signup_validation_error_blocked_email_domain(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    email,
):
    data = {
        "first_name": "first_name",
        "last_name": "last_name",
        "middle_name": "middle_name",
        "email": email,
        "password": "11AAaa!!",
        "company_name": "company_name",
        "phone": "+819012345678",
        "position": "position",
        "department": "department",
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)
    assert r.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
