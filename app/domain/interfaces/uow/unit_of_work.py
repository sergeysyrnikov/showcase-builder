"""Unit of Work interface."""

from abc import ABC, abstractmethod
from typing import Self

from app.domain.interfaces.repository.offer_repository import IOfferRepository
from app.domain.interfaces.repository.showcase_repository import IShowcaseRepository


class IUnitOfWork(ABC):
    """Interface for Unit of Work."""

    @abstractmethod
    async def __aenter__(self) -> Self:
        """Enter the async context manager."""
        pass

    @abstractmethod
    async def __aexit__(self, exc_type: object, exc: BaseException | None, tb: object) -> None:
        """Exit the async context manager."""
        pass

    @property
    @abstractmethod
    def showcases(self) -> IShowcaseRepository:
        """Showcase repository."""
        ...

    @property
    @abstractmethod
    def offers(self) -> IOfferRepository:
        """Offer repository."""
        ...
