import os
import secrets
from typing import Any, Dict, List, Optional, Union

from pydantic import (AnyHttpUrl, EmailStr, HttpUrl, PostgresDsn,
                      field_validator, ValidationInfo)
from pydantic_settings import SettingsConfigDict, BaseSettings
from sqlalchemy.engine import URL


class Settings(BaseSettings):
    ENV: str
    ORIGIN_URL: str
    API_SERVER_PATH_PREFIX: str = "/api/v1"
    API_SERVER_HOST: AnyHttpUrl
    SECRET_KEY: str = secrets.token_urlsafe(32)

    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = []

    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    def assemble_cors_origins(cls, v: Union[str, List[str]], values: ValidationInfo,) -> Union[List[str], str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)

    PROJECT_NAME: str

    SDS_SCAN_DB_HOST: str
    SDS_SCAN_DB_USER_NAME: str
    SDS_SCAN_DB_PASSWORD: str
    SDS_SCAN_DB_DATABASE: str
    SDS_SCAN_DB_DRIVER_NAME: Optional[str] = None
    SDS_SCAN_DB_PORT: Optional[str] = None
    SDS_SCAN_DB_SOCKET_DIR: Optional[str] = None
    SDS_SCAN_DB_CONNECTION_NAME: Optional[str] = None

    SQLALCHEMY_DATABASE_URI: Optional[PostgresDsn] = None

    @field_validator("SQLALCHEMY_DATABASE_URI", mode="before")
    def assemble_db_connection(cls, v: Optional[str], values: ValidationInfo,) -> Any:
        if isinstance(v, str):
            return v
        environment = os.getenv("ENV", "development")
        uri = None
        if environment in ("development", "test"):
            uri = f"postgresql://{values.data.get('SDS_SCAN_DB_USER_NAME')}:{values.data.get('SDS_SCAN_DB_PASSWORD')}@{values.data.get('SDS_SCAN_DB_HOST')}/{values.data.get('SDS_SCAN_DB_DATABASE')}"
        elif environment in ("stg", "preview", "prod"):
            uri = str(URL.create(
                drivername=os.getenv("SDS_SCAN_DB_DRIVER_NAME", ""),
                username=os.getenv("SDS_SCAN_DB_USER_NAME", ""),
                password=os.getenv("SDS_SCAN_DB_PASSWORD", ""),
                database=os.getenv("SDS_SCAN_DB_DATABASE", ""),
                host=os.getenv("SDS_SCAN_DB_HOST", ""),
                port=os.getenv("SDS_SCAN_DB_PORT", ""),
                query={
                    "unix_sock": f"""{os.getenv("SDS_SCAN_DB_SOCKET_DIR", "")}/{os.getenv("SDS_SCAN_DB_CONNECTION_NAME", "")}/.s.PGSQL.5432"""
                },
            ))
        else:
            uri = f"postgresql://{values.data.get('SDS_SCAN_DB_USER_NAME')}:{values.data.get('SDS_SCAN_DB_PASSWORD')}@{values.data.get('SDS_SCAN_DB_HOST')}/{values.data.get('SDS_SCAN_DB_DATABASE')}"

        return uri

    EMAILS_FROM_EMAIL: Optional[EmailStr] = None
    EMAILS_FROM_NAME: Optional[str] = None

    @field_validator("EMAILS_FROM_NAME")
    def get_project_name(cls, v: Optional[str], values: ValidationInfo) -> str:
        if not v:
            return values.data.get("PROJECT_NAME")
        return v

    EMAIL_RESET_TOKEN_EXPIRE_MINUTES: int = 24 * 60  # 1 day

    FIRST_SUPERUSER: EmailStr
    FIRST_SUPERUSER_PASSWORD: str
    FIRST_SUPERUSER_COMPANY_UUID: str

    SDS_GOLANG_API: str
    SDS_EXPORT_CREATE_SIMPLE_API: str

    SLACK_WEBHOOK_URL_SDS: str
    SLACK_WEBHOOK_URL_REGISTRATION: str
    SLACK_WEBHOOK_URL_PLAN: str
    SLACK_WEBHOOK_URL_LOG: str
    SLACK_WEBHOOK_URL_INQUIRY: str
    SLACK_WEBHOOK_URL_GENERAL_CHANNEL: str
    SLACK_WEBHOOK_URL_DYNAMIC_LIST: str

    STRIPE_SECRET_KEY: str

    AWS_SES_REGION: str
    AWS_SES_ACCESS_KEY: str
    AWS_SES_SECRET_KEY: str

    GOOGLE_APPLICATION_CREDENTIALS: str
    GOOGLE_STORAGE_BUCKET: str
    GOOGLE_STORAGE_BUCKET_SDS_ATTACHMENT: str
    GOOGLE_STORAGE_BUCKET_BULK_PDF_DOWNLOAD: str

    FIREBASE_CREDENTIALS: str

    BOT_USER_UUID: str

    ACCESS_LOG_BATCH_SIZE: int = 100
    ACCESS_LOG_BATCH_INTERVAL: int = 10  # sec
    ACCESS_LOG_SHUTDOWN_TIMEOUT: int = 10  # sec
    ACCESS_LOG_PUBSUB_TOPIC_ID: str

    model_config = SettingsConfigDict(case_sensitive=True)

    ZENDESK_SUBDOMAIN: str
    ZENDESK_API_TOKEN: str
    ZENDESK_EMAIL: str
    EMAIL_RECIPIENTS: str

    # OpenTelemetry
    OTEL_EXPORTER_OTLP_ENDPOINT: Optional[str] = None

    ASANA_ACCESS_TOKEN: str
    ASANA_CHECKLIST_PROJECT_ID: str
    
    DOCUMENT_REQUEST_URL: Optional[str] = None

    CLERK_SECRET_KEY: str
    CLERK_JWKS_PUBLIC_KEY: str


settings = Settings()
