import os
import logging
from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.middleware.cors import CORSMiddleware
from app.api.api_v1.api import api_router
from app.api.middleware.access_log import AccessLogMiddleware
from app.core.config import settings
from app.utils.i18n_middleware import I18nMiddleware
from app.utils.translator import Translator

# Ensure API_SERVER_PATH_PREFIX starts with a slash
api_prefix = settings.API_SERVER_PATH_PREFIX
if not api_prefix.startswith('/'):
    api_prefix = f"/{api_prefix}"

# Define API documentation URLs - ensure they start with /
docs_url = f"{api_prefix}/docs"
redoc_url = f"{api_prefix}/redoc"
openapi_url = f"{api_prefix}/openapi.json"

# Disable docs in production and staging
if os.getenv("ENV") == "prod" or os.getenv("ENV") == "stg":
    redoc_url = None
    docs_url = None
    openapi_url = None

# Create FastAPI app with all parameters
app = FastAPI(
    title=settings.PROJECT_NAME,
    docs_url=docs_url,
    redoc_url=redoc_url,
    openapi_url=openapi_url,
)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    exc_str = f"{exc}".replace("   ", " ")
    logging.error(f"{request}: {exc_str}")
    content = {"status_code": 10422, "message": exc_str, "data": None}
    return JSONResponse(
        content=content, status_code=status.HTTP_422_UNPROCESSABLE_ENTITY
    )

# Set all CORS enabled origins
if settings.BACKEND_CORS_ORIGINS:
    # Because pydantic automatically appends a trailing slash when converting to a URL format,
    # remove this unnecessary slash.
    origins = [str(origin).rstrip('/') for origin in settings.BACKEND_CORS_ORIGINS]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

app.add_middleware(I18nMiddleware)

if settings.ENV in ["dev", "stg", "prod"]:
    # Set middleware for access logging
    app.add_middleware(AccessLogMiddleware)

# Ensure the router prefix starts with a slash
router_prefix = api_prefix
app.include_router(api_router, prefix=router_prefix)