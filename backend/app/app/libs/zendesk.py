from zenpy import Zenpy
from app.core.config import settings
import traceback

def get_zenpy_client():
    """Zenpyクライアントを初期化して返す"""
    try:
        # 必要な設定値がすべて存在するかを確認
        if not settings.ZENDESK_EMAIL:
            raise ValueError("ZENDESK_EMAIL is not set in the configuration.")
        if not settings.ZENDESK_SUBDOMAIN:
            raise ValueError("ZENDESK_SUBDOMAIN is not set in the configuration.")
        if not settings.ZENDESK_API_TOKEN:
            raise ValueError("ZENDESK_API_TOKEN is not set in the configuration.")
        
        creds = {
            "email": settings.ZENDESK_EMAIL,
            "subdomain": settings.ZENDESK_SUBDOMAIN,
            "token": settings.ZENDESK_API_TOKEN,
        }

        print(f"Zenpy client initialized with email: {settings.ZENDESK_EMAIL}, subdomain: {settings.ZENDESK_SUBDOMAIN}")
        return Zenpy(**creds)

    except Exception as e:
        # エラー詳細をスタックトレース付きでログに記録
        print("Zenpy client initialization failed:")
        print(f"Error: {str(e)}")
        print("Traceback:")
        traceback.print_exc()
        raise