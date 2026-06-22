from abc import ABC, abstractmethod
from typing import Sequence

from app.domain.interfaces.repository.repository import IRepository
from app.domain.models.offer import Offer


class IOfferRepository(IRepository[Offer], ABC):
    """Repository interface for Offer entities."""

    @abstractmethod
    async def get_by_external_id(self, external_id: int) -> Offer | None:
        """Get an offer by its external ID (from widgetmarket API)."""
        ...

    @abstractmethod
    async def list_all(self) -> tuple[Sequence[Offer], int]:
        """List all available offers."""
        ...
