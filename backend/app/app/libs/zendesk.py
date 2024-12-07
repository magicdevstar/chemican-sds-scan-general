from zenpy import Zenpy
from app.core.config import settings

def get_zenpy_client():
    """Zenpyクライアントを初期化して返す"""
    creds = {
        "subdomain": settings.ZENDESK_SUBDOMAIN,
        "oauth_token": settings.ZENDESK_API_TOKEN,
    }
    return Zenpy(**creds)