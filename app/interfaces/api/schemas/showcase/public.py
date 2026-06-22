from typing import Self

from pydantic import BaseModel, Field

from app.domain.models.offer import Offer
from app.domain.models.showcase import Showcase

from ..offer.offer import OfferOutDto
from .showcase import ShowcaseOutDto


class PublicShowcaseOutDto(BaseModel):
    """Схема ответа для Public API (витрина + офферы)."""

    showcase: ShowcaseOutDto = Field(description="Данные витрины")
    offers: list[OfferOutDto] = Field(description="Список привязанных офферов")

    @classmethod
    def from_domain(cls, showcase: Showcase, offers: list[Offer]) -> Self:
        return cls(
            showcase=ShowcaseOutDto.from_domain(showcase),
            offers=[OfferOutDto.from_domain(offer) for offer in offers],
        )
