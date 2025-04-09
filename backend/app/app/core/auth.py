import httpx
from clerk_backend_api import Clerk
from clerk_backend_api.jwks_helpers import authenticate_request, verify_token, AuthenticateRequestOptions

from app.core.config import settings

sdk = Clerk(bearer_auth=settings.CLERK_SECRET_KEY)

auth_request_options = AuthenticateRequestOptions(
    authorized_parties=[settings.ORIGIN_URL],
)


def is_signed_in(request: httpx.Request):
    """
    Checks if the given request is signed in.

    Args:
        request (httpx.Request): The HTTP request to be checked.

    Returns:
        bool: True if the request is signed in, False otherwise.
    """
    request_state = sdk.authenticate_request(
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
    request_state = sdk.authenticate_request(
        request,
        auth_request_options,
    )
    return request_state
