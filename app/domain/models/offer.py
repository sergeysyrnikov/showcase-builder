from dataclasses import dataclass
from uuid import UUID


@dataclass(kw_only=True)
class Offer:
    """Domain model for Offer."""

    id: UUID | None = None
    external_id: int
    name: str
    url: str
    logo_url: str
    rounded_logo_url: str | None = None
    site_name: str

    # Основные параметры
    rate_from: float | None = None
    rate_to: float | None = None
    amount_from: float | None = None
    amount_to: float | None = None
    age_from: int | None = None
    age_to: int | None = None
    term_from: int | None = None
    term_to: int | None = None

    # Текстовые поля
    usp: str | None = None
    approval_rate: str | None = None
    legal_name: str | None = None
    inn: str | None = None
