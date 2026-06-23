from unittest.mock import AsyncMock
from uuid import UUID

import pytest

from app.application.commands import ListOffersCommand
from app.application.services import OfferService
from app.domain.models.offer import Offer


def _sample_offer(*, external_id: int = 344, name: str = "Pay P.S.") -> Offer:
    return Offer(
        id=UUID("22222222-2222-2222-2222-222222222221"),
        external_id=external_id,
        name=name,
        url="https://example.com/offer",
        logo_url="https://example.com/logo.png",
        site_name="Pay.Ps",
    )

    @pytest.mark.asyncio
    async def test_list_offers_applies_in_memory_pagination() -> None:
        repository = AsyncMock()
        offers = [_sample_offer(external_id=1), _sample_offer(external_id=2), _sample_offer(external_id=3)]
        repository.list_all.return_value = (offers, 3)
        service = OfferService(repository=repository)

        items, total = await service.list_offers(ListOffersCommand(limit=2, offset=1))

        assert items == offers
        assert total == 3
        repository.list_all.assert_awaited_once()


@pytest.mark.asyncio
async def test_list_offers_returns_empty_page() -> None:
    repository = AsyncMock()
    repository.list_all.return_value = ([], 0)
    service = OfferService(repository=repository)

    items, total = await service.list_offers(ListOffersCommand())

    assert items == []
    assert total == 0
