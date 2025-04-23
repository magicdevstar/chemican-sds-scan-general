import pytest
from fastapi import FastAPI
from jose import jwt
from starlette.testclient import TestClient

from app.api.middleware.access_log import (
    AccessLogMiddleware,
    shutdown_processing,
    start_log_processing,
    queue,
)
from app.core.config import settings

@pytest.fixture
def test_app():
    app = FastAPI()
    app.add_middleware(AccessLogMiddleware)
    return app


@pytest.fixture
def test_client(test_app):
    return TestClient(test_app)


@pytest.mark.parametrize(
    ["method", "path", "status_code", "content_type", "body", "authorization"],
    [
        ("GET", "/example", 404, "text/plain", None, None),
        ("POST", "/example", 200, "application/json", {"message": "test"}, None),
        ("POST", "/example", 200, "application/pdf", None, None),
        ("POST", "/example", 200, "application/json", {"message": "test"}, f"Bearer {jwt.encode({'sub': 'user', 'cid': 'company'}, settings.SECRET_KEY)}"),
        ("POST", "/example", 200, "application/json", {"message": "test"}, "Bearer invalid"),
        ("POST", "/example", 200, "application/json", {"message": "test"}, "Bearer"),
        ("POST", "/example", 200, "application/json", {"message": "test"}, ""),
    ],
    ids=[
        "GET request with 404 status code",
        "POST request with 200 status code and JSON body",
        "POST request with 200 status code and other content type",
        "POST request with 200 status code and JSON body and valid jwt",
        "POST request with 200 status code and JSON body and invalid jwt",
        "POST request with 200 status code and JSON body and empty token",
        "POST request with 200 status code and JSON body and empty header",
    ]
)
async def test_access_log_middleware(test_app, method, path, status_code, content_type, body, authorization):
    with TestClient(test_app) as client:
        headers = {"content-type": content_type}
        if authorization:
            headers["authorization"] = authorization
        response = client.request(method=method, url=path, json=body, headers=headers)
        assert response.status_code == status_code

    log_entry = await queue.get()
    assert log_entry["method"] == method
    assert log_entry["status"] == status_code
    assert log_entry["path"] == path
    assert log_entry["content_type"] == content_type
    assert log_entry["body"] == body
    assert "duration" in log_entry
    if authorization and authorization.startswith("Bearer e"):
        assert log_entry["user_id"] == "user"
        assert log_entry["company_id"] == "company"
    else:
        assert log_entry["user_id"] is None
        assert log_entry["company_id"] is None

@pytest.mark.asyncio
async def test_shutdown_processing():
    await queue.put({"message": "testdata"})

    task = start_log_processing()

    await shutdown_processing(task)
    assert queue.empty()
