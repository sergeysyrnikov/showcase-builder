from abc import ABC, abstractmethod
from typing import Sequence
from uuid import UUID

from app.domain.interfaces.repository.repository import IRepository
from app.domain.models.showcase import Showcase


class IShowcaseRepository(IRepository[Showcase], ABC):
    """Repository interface for Showcase entities."""

    @abstractmethod
    async def get_by_slug(self, slug: str) -> Showcase | None:
        """Get a showcase by its URL slug."""
        ...

    @abstractmethod
    async def get_by_domain(self, domain: str) -> Showcase | None:
        """Get a showcase by its tracking domain."""
        ...

    @abstractmethod
    async def list_all(self, *, limit: int = 100, offset: int = 0) -> tuple[Sequence[Showcase], int]:
        """List showcases with pagination."""
        ...

    @abstractmethod
    async def patch_by_id(self, _id: UUID, **updates: dict) -> Showcase | None:
        """Update a showcase by ID."""
        ...

    @abstractmethod
    async def delete_by_id(self, _id: UUID) -> bool:
        """Delete a showcase by ID."""
        ...
