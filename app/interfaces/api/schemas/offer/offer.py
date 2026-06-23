from typing import Self
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.core.constants.field_lengths import INN_MAX_LENGTH, NAME_MAX_LENGTH, URL_MAX_LENGTH
from app.domain.models.offer import Offer


class ImportOfferInDto(BaseModel):
    """Схема импорта оффера из Widgetmarket."""

    external_id: int = Field(description="Внешний ID (widgetmarket)")


class OfferInDto(BaseModel):
    """Схема создания оффера."""

    external_id: int = Field(description="Внешний ID (widgetmarket)")
    name: str = Field(max_length=NAME_MAX_LENGTH, description="Название оффера")
    url: str = Field(max_length=URL_MAX_LENGTH, description="Ссылка на оффер")
    logo_url: str = Field(max_length=URL_MAX_LENGTH, description="Ссылка на логотип")
    rounded_logo_url: str | None = Field(default=None, max_length=URL_MAX_LENGTH, description="Ссылка на круглое лого")
    site_name: str = Field(max_length=NAME_MAX_LENGTH, description="Название сайта МФО")

    rate_from: float | None = Field(default=None, description="Ставка от")
    rate_to: float | None = Field(default=None, description="Ставка до")
    amount_from: float | None = Field(default=None, description="Сумма от")
    amount_to: float | None = Field(default=None, description="Сумма до")
    age_from: int | None = Field(default=None, description="Возраст от")
    age_to: int | None = Field(default=None, description="Возраст до")
    term_from: int | None = Field(default=None, description="Срок от")
    term_to: int | None = Field(default=None, description="Срок до")

    usp: str | None = Field(default=None, description="УТП")
    approval_rate: str | None = Field(default=None, description="% одобрения")
    legal_name: str | None = Field(default=None, description="Юридическое название")
    inn: str | None = Field(default=None, max_length=INN_MAX_LENGTH, description="ИНН")


class OfferPatchDto(BaseModel):
    """Схема редактирования оффера."""

    external_id: int | None = Field(default=None, description="Внешний ID (widgetmarket)")
    name: str | None = Field(default=None, max_length=NAME_MAX_LENGTH, description="Название оффера")
    url: str | None = Field(default=None, max_length=URL_MAX_LENGTH, description="Ссылка на оффер")
    logo_url: str | None = Field(default=None, max_length=URL_MAX_LENGTH, description="Ссылка на логотип")
    rounded_logo_url: str | None = Field(default=None, max_length=URL_MAX_LENGTH, description="Ссылка на круглое лого")
    site_name: str | None = Field(default=None, max_length=NAME_MAX_LENGTH, description="Название сайта МФО")

    rate_from: float | None = Field(default=None, description="Ставка от")
    rate_to: float | None = Field(default=None, description="Ставка до")
    amount_from: float | None = Field(default=None, description="Сумма от")
    amount_to: float | None = Field(default=None, description="Сумма до")
    age_from: int | None = Field(default=None, description="Возраст от")
    age_to: int | None = Field(default=None, description="Возраст до")
    term_from: int | None = Field(default=None, description="Срок от")
    term_to: int | None = Field(default=None, description="Срок до")

    usp: str | None = Field(default=None, description="УТП")
    approval_rate: str | None = Field(default=None, description="% одобрения")
    legal_name: str | None = Field(default=None, description="Юридическое название")
    inn: str | None = Field(default=None, max_length=INN_MAX_LENGTH, description="ИНН")


class OfferOutDto(BaseModel):
    """Схема ответа для оффера."""

    id: UUID = Field(description="Внутренний ID оффера")
    external_id: int = Field(description="Внешний ID (widgetmarket)")
    name: str = Field(max_length=NAME_MAX_LENGTH, description="Название оффера")
    url: str = Field(max_length=URL_MAX_LENGTH, description="Ссылка на оффер")
    logo_url: str = Field(max_length=URL_MAX_LENGTH, description="Ссылка на логотип")
    rounded_logo_url: str | None = Field(default=None, max_length=URL_MAX_LENGTH, description="Ссылка на круглое лого")
    site_name: str = Field(max_length=NAME_MAX_LENGTH, description="Название сайта МФО")

    rate_from: float | None = Field(default=None, description="Ставка от")
    rate_to: float | None = Field(default=None, description="Ставка до")
    amount_from: float | None = Field(default=None, description="Сумма от")
    amount_to: float | None = Field(default=None, description="Сумма до")
    age_from: int | None = Field(default=None, description="Возраст от")
    age_to: int | None = Field(default=None, description="Возраст до")
    term_from: int | None = Field(default=None, description="Срок от")
    term_to: int | None = Field(default=None, description="Срок до")

    usp: str | None = Field(default=None, description="УТП")
    approval_rate: str | None = Field(default=None, description="% одобрения")
    legal_name: str | None = Field(default=None, description="Юридическое название")
    inn: str | None = Field(default=None, max_length=INN_MAX_LENGTH, description="ИНН")

    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def from_domain(cls, domain_model: Offer) -> Self:
        return cls.model_validate(domain_model)


class ListOffersOutDto(BaseModel):
    """Схема ответа для списка офферов."""

    items: list[OfferOutDto] = Field(description="Список офферов")
    total: int = Field(description="Общее количество офферов")
