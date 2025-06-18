from app.api.api_v1.endpoints.general import (
    company,
    create_simple,
    dynamic_list,
    dynamic_list_result,
    info,
    job,
    login,
    sds,
    signup,
    users,
    utils,
    test,
)
from app.core.config import settings
from app.plugin.cloud_logger import CloudLogger
from app.api.middleware.access_log import lifespan
from fastapi import APIRouter

cloud_logger = CloudLogger()

api_router = APIRouter()
api_router.lifespan_context = lifespan
# general用API
api_router.include_router(
    create_simple.router, prefix="/create_simple", tags=["create_simple"]
)
api_router.include_router(signup.router, prefix="/signup", tags=["signup"])
api_router.include_router(info.router, prefix="/info", tags=["info"])
api_router.include_router(job.router, prefix="/job", tags=["job"])
api_router.include_router(login.router, tags=["login"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(sds.router, prefix="/sdses", tags=["sdses"])
api_router.include_router(company.router, prefix="/companies", tags=["companies"])
api_router.include_router(utils.router, prefix="/utils", tags=["utils"])
api_router.include_router(
    dynamic_list.router, prefix="/dynamic_lists", tags=["dynamic_lists"]
)
api_router.include_router(
    dynamic_list_result.router,
    prefix="/dynamic_list_results",
    tags=["dynamic_list_results"],
)

# テスト用API
if settings.ENV == "e2e" and settings.ORIGIN_URL == "http://localhost:8080" and settings.API_SERVER_HOST.host == "localhost":
    cloud_logger.log(
        "critical", "SECURITY WARNING: The app is running in e2e mode with unsafe mocking routes activated. This should NEVER happen in any production environment.")
    api_router.include_router(test.router, prefix="/test", tags=["test"])
