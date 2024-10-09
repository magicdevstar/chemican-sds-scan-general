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


@pytest.mark.asyncio
async def test_access_log_middleware(test_app):
    with TestClient(test_app) as client:
        response = client.get("/example")
        assert response.status_code == 404

    log_entry = await queue.get()
    assert log_entry["method"] == "GET"
    assert log_entry["status"] == 404
    assert "duration" in log_entry


@pytest.mark.asyncio
async def test_shutdown_processing():
    await queue.put({"message": "testdata"})

    task = start_log_processing()

    await shutdown_processing(task)
    assert queue.empty()
