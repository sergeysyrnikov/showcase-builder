from fastapi import APIRouter
from fastapi.responses import FileResponse

router = APIRouter(tags=["Frontend"])
INDEX_HTML_PATH = "app/templates/index.html"
ADMIN_HTML_PATH = "app/templates/admin.html"


@router.get(
    "/admin",
    summary="Получить HTML админки",
    description="Возвращает статический HTML интерфейса конструктора витрин.",
)
async def get_admin_html() -> FileResponse:
    """Возвращает статический HTML файл админки."""
    return FileResponse(ADMIN_HTML_PATH)


@router.get(
    "/",
    summary="Получить HTML витрины",
    description="Возвращает статический HTML клиентского приложения.",
)
async def get_showcase_html() -> FileResponse:
    """Возвращает статический HTML файл для витрины."""
    return FileResponse(INDEX_HTML_PATH)


@router.get(
    "/{slug}",
    summary="Получить HTML витрины по slug",
    description="Возвращает тот же HTML файл; slug используется клиентским JS для загрузки Public API.",
)
async def get_showcase_html_by_slug(slug: str) -> FileResponse:
    """Возвращает статический HTML файл для витрины по slug."""
    return FileResponse(INDEX_HTML_PATH)
