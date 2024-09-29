from app.api.api_v1.endpoints.general import (company, create_simple,
                                              dynamic_list,
                                              dynamic_list_result, info, login,
                                              sds, signup, users,
                                              utils, test)
from app.core.config import settings
from app.api.middleware.access_log import lifespan
from fastapi import APIRouter

api_router = APIRouter()
api_router.lifespan_context = lifespan
# general用API
api_router.include_router(
    create_simple.router, prefix="/create_simple", tags=["create_simple"]
)
api_router.include_router(signup.router, prefix="/signup", tags=["signup"])
api_router.include_router(info.router, prefix="/info", tags=["info"])
api_router.include_router(login.router, tags=["login"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(sds.router, prefix="/sdses", tags=["sdses"])
api_router.include_router(
    company.router, prefix="/companies", tags=["companies"])
api_router.include_router(utils.router, prefix="/utils", tags=["utils"])
api_router.include_router(
    dynamic_list.router, prefix="/dynamic_lists", tags=["dynamic_lists"])
api_router.include_router(dynamic_list_result.router,
                          prefix="/dynamic_list_results", tags=["dynamic_list_results"])

# テスト用API
if settings.ENV == "e2e":
    api_router.include_router(test.router, prefix="/test", tags=["test"])
