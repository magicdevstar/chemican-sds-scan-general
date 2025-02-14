import pytest
from fastapi import FastAPI
from starlette.testclient import TestClient
from app.api.middleware.access_log import (
    AccessLogMiddleware,
    shutdown_processing,
    start_log_processing,
    queue,
)


@pytest.fixture
def test_app():
    app = FastAPI()
    app.add_middleware(AccessLogMiddleware)
    return app


@pytest.fixture
def test_client(test_app):
    return TestClient(test_app)


@pytest.mark.parametrize(
    ["method", "path", "status_code", "content_type", "body"],
    [
        ("GET", "/example", 404, "text/plain", None),
        ("POST", "/example", 200, "application/json", {"message": "test"}),
        ("POST", "/example", 200, "application/pdf", None),
    ],
    ids=[
        "GET request with 404 status code",
        "POST request with 200 status code and JSON body",
        "POST request with 200 status code and other content type",
    ]
)
async def test_access_log_middleware(test_app, method, path, status_code, content_type, body):
    with TestClient(test_app) as client:
        response = client.request(
            method=method, url=path, json=body, headers={
                "content-type": content_type}
        )
        assert response.status_code == status_code

    log_entry = await queue.get()
    assert log_entry["method"] == method
    assert log_entry["status"] == status_code
    assert log_entry["path"] == path
    assert log_entry["content_type"] == content_type
    assert log_entry["body"] == body
    assert "duration" in log_entry


@pytest.mark.asyncio
async def test_shutdown_processing():
    await queue.put({"message": "testdata"})

    task = start_log_processing()

    await shutdown_processing(task)
    assert queue.empty()
