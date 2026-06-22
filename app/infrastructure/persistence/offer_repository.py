from typing import Sequence
from uuid import UUID

from sqlalchemy import func, select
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

    async def list_all(
        self, *, limit: int = 100, offset: int = 0, ids: list[UUID] | None = None
    ) -> tuple[Sequence[DomainOffer], int]:
        stmt = select(Offer)
        if ids is not None:
            stmt = stmt.where(Offer.id.in_(ids))

        stmt = stmt.order_by(Offer.updated_at.desc()).limit(limit).offset(offset)
        result = await self._session.execute(stmt)
        models = result.scalars().all()

        # total count
        count_stmt = select(func.count()).select_from(Offer)
        if ids is not None:
            count_stmt = count_stmt.where(Offer.id.in_(ids))

        total = await self._session.scalar(count_stmt) or 0

        return [m.to_domain() for m in models], total

    async def patch_by_id(self, _id: UUID, **updates: dict) -> DomainOffer | None:
        stmt = select(Offer).where(Offer.id == _id).with_for_update()
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        if model is None:
            return None

        for key, value in updates.items():
            if hasattr(model, key):
                setattr(model, key, value)

        await self._session.flush()
        return model.to_domain()

    async def delete_by_id(self, _id: UUID) -> bool:
        stmt = select(Offer).where(Offer.id == _id)
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        if model is None:
            return False

        await self._session.delete(model)
        await self._session.flush()
        return True
