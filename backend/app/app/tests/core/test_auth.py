from unittest.mock import patch, MagicMock
from clerk_backend_api import models


def test_user_creation_retry_on_429(monkeypatch):
    # adjust import as needed
    from app.core.auth import clerk, create_clerk_user

    sdk_error = models.SDKError("Too many requests", status_code=429)
    sdk_error.raw_response = MagicMock()
    sdk_error.raw_response.headers = {"Retry-After": "1"}

    mock_create = MagicMock(side_effect=[sdk_error, {"id": "mock_user"}])
    monkeypatch.setattr(clerk.users, "create", mock_create)

    res = create_clerk_user("u123", "c456", "test@example.com", "hashed_pw")
    assert res == {"id": "mock_user"}
    assert mock_create.call_count == 2
