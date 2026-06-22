from typing import Sequence
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.interfaces.repository.offer_repository import IOfferRepository
from app.domain.models.offer import Offer as DomainOffer
from app.infrastructure.persistence.models.offer import Offer


class OfferRepository(IOfferRepository):
    """SQLAlchemy implementation of IOfferRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def save(self, item: DomainOffer) -> UUID:
        model = Offer.from_domain(item)
        self._session.add(model)
        await self._session.flush()
        return model.id

    async def get_by_id(self, _id: UUID) -> DomainOffer | None:
        model = await self._session.get(Offer, _id)
        if model is None:
            return None
        return model.to_domain()

    async def get_by_external_id(self, external_id: int) -> DomainOffer | None:
        stmt = select(Offer).where(Offer.external_id == external_id)
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        if model is None:
            return None
        return model.to_domain()

    async def list_all(self) -> tuple[Sequence[DomainOffer], int]:
        stmt = select(Offer)
        result = await self._session.execute(stmt)
        models = result.scalars().all()

        # total count
        total = len(models)

        return [m.to_domain() for m in models], total
