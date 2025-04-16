import httpx
from clerk_backend_api import Clerk
from clerk_backend_api.jwks_helpers import authenticate_request, verify_token, AuthenticateRequestOptions

from app.core.config import settings

clerk = Clerk(bearer_auth=settings.CLERK_SECRET_KEY)

auth_request_options = AuthenticateRequestOptions(
    authorized_parties=[settings.ORIGIN_URL],
    jwt_key=settings.CLERK_JWKS_PUBLIC_KEY,
)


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


def update_clerk_user_password(user_uuid: str, hashed_password: str):
    """
    Updates the Clerk user with the given user UUID and hashed password.

    Args:
        user_uuid (str): The UUID of the user to be updated.
        hashed_password (str): The hashed password to be set for the user.
    """
    clerk_users = clerk.users.list(request={"external_id": [user_uuid]})
    clerk_user = clerk_users[0]
    res = clerk.users.update(
        user_id=clerk_user.id, password_digest=hashed_password, password_hasher="bcrypt", sign_out_of_other_sessions=True)
    assert res is not None

    return res


def create_clerk_user(user_uuid: str, company_uuid: str, email: str, hashed_password: str):
    """
    Creates a new Clerk user with the given user UUID, email, and hashed password.

    Args:
        user_uuid (str): The UUID of the user to be created.
        email (str): The email of the user to be created.
        hashed_password (str): The hashed password to be set for the user.
    """
    res = clerk.users.create(request={
        "external_id": user_uuid,
        "email_address": email,
        "password_digest": hashed_password,
        "password_hasher": "bcrypt",
        "public_metadata": {
            "company_id": company_uuid
        },
    })

    assert res is not None

    return res
