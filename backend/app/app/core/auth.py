import httpx
import time
from clerk_backend_api import Clerk, models
from clerk_backend_api.jwks_helpers import authenticate_request, verify_token, AuthenticateRequestOptions

from app.core.config import settings
from app.plugin.cloud_logger import CloudLogger

clerk = Clerk(bearer_auth=settings.CLERK_SECRET_KEY)

auth_request_options = AuthenticateRequestOptions(
    authorized_parties=[settings.ORIGIN_URL],
    jwt_key=settings.CLERK_JWKS_PUBLIC_KEY,
)
cloud_logger = CloudLogger()


def is_signed_in(request: httpx.Request):
    """
    Checks if the given request is signed in.

    Args:
        request (httpx.Request): The HTTP request to be checked.

    Returns:
        bool: True if the request is signed in, False otherwise.
    """
    request_state = clerk.authenticate_request(
        request,
        auth_request_options,
    )
    return request_state.is_signed_in


def get_auth(request: httpx.Request):
    """
    Authenticates the given request and returns the request state.

    Args:
        request (httpx.Request): The HTTP request to be authenticated.

    Returns:
        RequestState: The state of the authenticated request.
    """
    request_state = clerk.authenticate_request(
        request,
        auth_request_options,
    )
    return request_state


def get_clerk_user_by_uuid(user_uuid: str):
    """
    Retrieves a Clerk user by their UUID.

    Args:
        user_uuid (str): The UUID of the user to be retrieved.

    Returns:
        models.User: The Clerk user object.
    """
    clerk_users = clerk.users.list(request={"external_id": [user_uuid]})
    if not clerk_users:
        cloud_logger.log(
            "error", f"Clerk user associated with uuid {user_uuid} not found. This should not happen and suggests that there is a discrepancy between the Clerk and the database.")
        raise ValueError("Clerk user not found")
    return clerk_users[0]


def update_clerk_user_password(user_uuid: str, hashed_password: str):
    """
    Updates the Clerk user with the given user UUID and hashed password.

    Args:
        user_uuid (str): The UUID of the user to be updated.
        hashed_password (str): The hashed password to be set for the user.
    """
    clerk_user = get_clerk_user_by_uuid(user_uuid)
    res = clerk.users.update(
        user_id=clerk_user.id, password_digest=hashed_password, password_hasher="bcrypt", sign_out_of_other_sessions=True)
    assert res is not None

    return res


def create_clerk_user(user_uuid: str, company_uuid: str, email: str, hashed_password: str, attempts: int = 0):
    """
    Creates a new Clerk user with the given user UUID, email, and hashed password.

    Args:
        user_uuid (str): The UUID of the user to be created.
        email (str): The email of the user to be created.
        hashed_password (str): The hashed password to be set for the user.
        attempts (int): The number of previous attempts.
    """
    if attempts >= 5:
        raise Exception("Max retry attempts reached")

    try:
        res = clerk.users.create(request={
            "external_id": user_uuid,
            "email_address": [email],
            "password_digest": hashed_password,
            "password_hasher": "bcrypt",
            "public_metadata": {
                "company_id": company_uuid
            },
        })
    except models.SDKError as e:
        if e.status_code == 429:
            retry_after = 10
            if e.raw_response and e.raw_response.headers.get("Retry-After"):
                try:
                    retry_after = int(e.raw_response.headers["Retry-After"])
                except ValueError:
                    pass
            time.sleep(retry_after)
            return create_clerk_user(user_uuid, company_uuid, email, hashed_password, attempts + 1)
        raise

    assert res is not None
    return res


def delete_clerk_user(user_uuid: str, attempts: int = 0):
    """
    Deletes the Clerk user with the given user UUID.

    Args:
        user_uuid (str): The UUID of the user to be deleted.
        attempts (int): The number of previous attempts.
    """
    if attempts >= 5:
        raise Exception("Max retry attempts reached")

    try:
        clerk_user = get_clerk_user_by_uuid(user_uuid)
        res = clerk.users.delete(user_id=clerk_user.id)
    except models.SDKError as e:
        if e.status_code == 429:
            retry_after = 10
            if e.raw_response and e.raw_response.headers.get("Retry-After"):
                try:
                    retry_after = int(e.raw_response.headers["Retry-After"])
                except ValueError:
                    pass
            time.sleep(retry_after)
            return delete_clerk_user(user_uuid, attempts + 1)
        raise

    assert res is not None
    return res


def delete_clerk_users(user_uuids: list[str]):
    """
    Deletes multiple Clerk users with the given user UUIDs.

    Args:
        user_uuids (list[str]): The list of UUIDs of the users to be deleted.
    """
    for user_uuid in user_uuids:
        delete_clerk_user(user_uuid)


def get_clerk_users_by_uuid(user_uuids: list[str]):
    """
    Retrieves Clerk users by their UUIDs.

    Args:
        user_ids (list[str]): The list of UUIDs of the users to be retrieved.

    Returns:
        list[models.User]: The list of Clerk users.
    """
    clerk_users = clerk.users.list(request={"external_id": user_uuids})
    assert clerk_users is not None
    if len(clerk_users) != len(user_uuids):
        cloud_logger.log(
            "warn",
            f"(Some) Clerk user associated with uuids {user_uuids} not found. This should not happen and suggests that there is a discrepancy between the Clerk and the database.",
        )
    return clerk_users
