"""Response schemas for API."""

from typing import Any

from pydantic import BaseModel, Field


class ErrorDetail(BaseModel):
    """Error detail schema."""

    code: str = Field(..., description="Код ошибки")
    message: str = Field(..., description="Текст ошибки")
    details: dict[str, Any] | None = Field(None, description="Дополнительные детали ошибки")


class ErrorResponse(BaseModel):
    """Error response schema."""

    status: str = Field("error", description="Статус ответа")
    error: ErrorDetail = Field(..., description="Информация об ошибке")


class SuccessResponse(BaseModel):
    """Success response schema."""

    status: str = Field("success", description="Статус ответа")
    data: dict[str, Any] | None = Field(None, description="Данные ответа")
    message: str | None = Field(None, description="Сообщение об успешном выполнении")
