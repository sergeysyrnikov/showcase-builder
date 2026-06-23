from typing import Sequence
from uuid import UUID

from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.interfaces.repository.showcase_repository import IShowcaseRepository
from app.domain.models.showcase import Showcase as DomainShowcase
from app.infrastructure.persistence.models.showcase import Showcase


class ShowcaseRepository(IShowcaseRepository):
    """SQLAlchemy implementation of IShowcaseRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def save(self, item: DomainShowcase) -> UUID:
        model = Showcase.from_domain(item)
        if item.offer_ids is not None:
            from app.infrastructure.persistence.models.showcase_offers import ShowcaseOffer

            model.showcase_offers = [
                ShowcaseOffer(offer_id=oid, sort_order=idx) for idx, oid in enumerate(item.offer_ids)
            ]

        self._session.add(model)
        await self._session.flush()
        return model.id

    async def get_by_id(self, _id: UUID) -> DomainShowcase | None:
        model = await self._session.get(Showcase, _id)
        if model is None:
            return None
        return model.to_domain()

    async def get_by_slug(self, slug: str) -> DomainShowcase | None:
        stmt = select(Showcase).where(Showcase.slug == slug)
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        if model is None:
            return None
        return model.to_domain()

    async def get_by_domain(self, domain: str) -> DomainShowcase | None:
        stmt = select(Showcase).where(Showcase.tracking_domain == domain)
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        if model is None:
            return None
        return model.to_domain()

    async def list_all(self, *, limit: int = 100, offset: int = 0) -> tuple[Sequence[DomainShowcase], int]:
        stmt = select(Showcase).order_by(Showcase.updated_at.desc()).limit(limit).offset(offset)
        result = await self._session.execute(stmt)
        models = result.scalars().all()

        count_stmt = select(func.count()).select_from(Showcase)
        total = await self._session.scalar(count_stmt) or 0

        return [m.to_domain() for m in models], total

    async def patch_by_id(self, _id: UUID, **updates: dict) -> DomainShowcase | None:
        stmt = select(Showcase).where(Showcase.id == _id).with_for_update()
        result = await self._session.execute(stmt)
        model = result.scalar_one_or_none()
        if model is None:
            return None

        offer_ids = updates.pop("offer_ids", None)

        for key, value in updates.items():
            if hasattr(model, key) and getattr(model, key) != value:
                setattr(model, key, value)

        if offer_ids is not None:
            current_offer_ids = [so.offer_id for so in model.showcase_offers]
            if current_offer_ids != offer_ids:
                from app.infrastructure.persistence.models.showcase_offers import ShowcaseOffer

                model.showcase_offers = [
                    ShowcaseOffer(offer_id=oid, sort_order=idx) for idx, oid in enumerate(offer_ids)
                ]

        await self._session.flush()
        return model.to_domain()

    async def delete_by_id(self, _id: UUID) -> bool:
        stmt = delete(Showcase).where(Showcase.id == _id)
        result = await self._session.execute(stmt)
        await self._session.flush()
        return getattr(result, "rowcount", 0) > 0
