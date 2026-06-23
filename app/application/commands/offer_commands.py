from dataclasses import dataclass
from uuid import UUID


@dataclass
class ListOffersCommand:
    limit: int = 50
    offset: int = 0
    ids: list[UUID] | None = None


@dataclass
class ImportOfferCommand:
    external_id: int


@dataclass
class CreateOfferCommand:
    external_id: int
    name: str
    url: str
    logo_url: str
    site_name: str
    rounded_logo_url: str | None = None
    rate_from: float | None = None
    rate_to: float | None = None
    amount_from: float | None = None
    amount_to: float | None = None
    age_from: int | None = None
    age_to: int | None = None
    term_from: int | None = None
    term_to: int | None = None
    usp: str | None = None
    approval_rate: str | None = None
    legal_name: str | None = None
    inn: str | None = None


@dataclass
class PatchOfferCommand:
    id: UUID
    external_id: int | None = None
    name: str | None = None
    url: str | None = None
    logo_url: str | None = None
    site_name: str | None = None
    rounded_logo_url: str | None = None
    rate_from: float | None = None
    rate_to: float | None = None
    amount_from: float | None = None
    amount_to: float | None = None
    age_from: int | None = None
    age_to: int | None = None
    term_from: int | None = None
    term_to: int | None = None
    usp: str | None = None
    approval_rate: str | None = None
    legal_name: str | None = None
    inn: str | None = None


@dataclass
class DeleteOfferCommand:
    id: UUID
