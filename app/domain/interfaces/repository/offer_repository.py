from abc import ABC, abstractmethod
from typing import Sequence
from uuid import UUID

from app.domain.interfaces.repository.repository import IRepository
from app.domain.models.offer import Offer


class IOfferRepository(IRepository[Offer], ABC):
    """Repository interface for Offer entities."""

    @abstractmethod
    async def get_by_external_id(self, external_id: int) -> Offer | None:
        """Get an offer by its external ID (from widgetmarket API)."""
        ...

    @abstractmethod
    async def list_all(
        self, *, limit: int = 100, offset: int = 0, ids: list[UUID] | None = None
    ) -> tuple[Sequence[Offer], int]:
        """List offers with pagination and optional filtering by IDs."""
        ...

    @abstractmethod
    async def patch_by_id(self, _id: UUID, **updates: dict) -> Offer | None:
        """Update an offer by ID."""
        ...

    @abstractmethod
    async def delete_by_id(self, _id: UUID) -> bool:
        """Delete an offer by ID."""
        ...
