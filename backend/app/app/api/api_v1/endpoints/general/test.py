from typing import Any, Dict

import os
from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import JSONResponse
from unittest.mock import patch
from app.plugin.cloud_logger import CloudLogger
from types import SimpleNamespace

router = APIRouter()

active_mocks = {}

def to_object(data):
    """
    Recursively converts a dictionary (or nested dictionaries) into a SimpleNamespace
    to allow dot-style access.
    """
    if isinstance(data, dict):
        return SimpleNamespace(**{key: to_object(value) for key, value in data.items()})
    if isinstance(data, list):
        return [to_object(item) for item in data]
    return data

@router.post("/set-mock", status_code=200)
async def dynamic_mock(request: Request, plain: str = "false") -> Any:
    global active_mocks
    try:
        body = await request.json()
        for path, return_value in body.items():
            if path in active_mocks:
                active_mocks[path].stop()

            # Recursively convert dicts to objects
            if isinstance(return_value, dict) and not plain == "true":
                return_value = to_object(return_value)

            mock = patch(path, return_value=return_value)
            mock.start()
            active_mocks[path] = mock

        CloudLogger().log("info", "Mocks applied successfully", body, f"Set as dict: {plain}")
        return JSONResponse(content={"message": "Mocks applied successfully", "mocked_paths": list(body.keys())})
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error while applying mocks: {str(e)}")


@router.post("/mock-email", status_code=200)
async def mock_email(request: Request) -> Any:
    """
    Mock the send_email function by writing a file to the local filesystem.
    """
    global active_mocks
    try:
        def mock_send_email(*args, **kwargs):
            """
            Custom mock implementation for send_email.
            Writes email details to a file on the filesystem.
            """
            toList = kwargs.get("toList", [])
            ccList = kwargs.get("ccList", [])
            bccList = kwargs.get("bccList", [])
            subject = kwargs.get("subject", "")
            content = kwargs.get("content", "").replace("\\n", "\n")
            files = kwargs.get("files", [])
            email_message = f"To: {toList}\nCc: {ccList}\nBcc: {bccList}\nSubject: {subject}\nContent: {content}\nFiles: {files}\n\n"
            
            articats_dir =  os.environ.get("E2E_ARTIFACTS_DIR", "/app/artifacts")
            file_path = articats_dir + "/mock_emails.log"
            with open(file_path, "a") as file:
                file.write(email_message)
            CloudLogger().log("info", f"Email details written to {file_path}")

        body = await request.json()
        path = body.get("path", "app.plugin.aws.send_email")

        # Patch the send_email function
        mock = patch(path, side_effect=mock_send_email)
        mock.start()
        active_mocks[path] = mock

        CloudLogger().log("info", "Email function mocked successfully")
        return JSONResponse(content={"message": "Email function mocked successfully"})
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error while mocking email: {str(e)}")


@router.post("/clear-mocks", status_code=200)
async def clear_mocks() -> Any:
    """
    Clear all active mocks.
    """
    global active_mocks
    try:
        for path, mock in active_mocks.items():
            mock.stop()
        active_mocks.clear()

        # Delete the mock email log file if exists
        articats_dir =  os.environ.get("E2E_ARTIFACTS_DIR", "/app/artifacts")
        file_path = articats_dir + "/mock_emails.log"
        try:
            with open(file_path, "w") as file:
                file.write("")
        except FileNotFoundError:
            pass

        CloudLogger().log("info", "All mocks cleared successfully")
        return JSONResponse(content={"message": "All mocks cleared successfully"})
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error while clearing mocks: {str(e)}")
