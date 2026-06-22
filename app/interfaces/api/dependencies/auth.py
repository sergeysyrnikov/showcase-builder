from typing import Annotated

from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader

from app.core.config.settings import settings

api_key_header = APIKeyHeader(name="X-API-KEY", auto_error=False)


def verify_api_key(api_key: Annotated[str | None, Security(api_key_header)]) -> str:
    """Verify that the provided API key matches the configured ADMIN_API_KEY."""
    if not api_key or api_key != settings.app.admin_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API Key",
        )
    return api_key
