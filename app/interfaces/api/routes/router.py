from fastapi import APIRouter

from app.interfaces.api.routes.admin_offers import router as admin_offers_router
from app.interfaces.api.routes.admin_showcases import router as admin_showcases_router
from app.interfaces.api.routes.base import root_router
from app.interfaces.api.routes.frontend import router as frontend_router
from app.interfaces.api.routes.health import router as health_router
from app.interfaces.api.routes.public_showcase import router as public_showcase_router

main_router = APIRouter(
    prefix="/api/v1",
)

router = APIRouter()

main_router.include_router(health_router)
main_router.include_router(root_router)
main_router.include_router(admin_showcases_router)
main_router.include_router(admin_offers_router)

router.include_router(main_router)
router.include_router(public_showcase_router, prefix="/api/v1")
router.include_router(frontend_router)
