import contextvars
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request

# Create a context variable for locale
current_locale = contextvars.ContextVar('current_locale', default='ja-JP')

class I18nMiddleware(BaseHTTPMiddleware):
    WHITE_LIST = ['en-US', 'ja-JP']

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint):
        locale = request.headers.get('locale', None) or \
                 request.path_params.get('locale', None) or \
                 request.query_params.get('locale', None) or \
                 'ja-JP'

        if locale not in self.WHITE_LIST:
            locale = 'ja-JP'
        
        # Set the locale in the context variable
        current_locale.set(locale)

        return await call_next(request)