from unittest.mock import AsyncMock, MagicMock
from uuid import UUID

import pytest

from app.domain.models.offer import Offer as DomainOffer
from app.infrastructure.persistence.models.offer import Offer as OfferModel
from app.infrastructure.persistence.offer_repository import OfferRepository

_OFFER_ID = UUID("22222222-2222-2222-2222-222222222221")


def _domain_offer(*, external_id: int = 344) -> DomainOffer:
    return DomainOffer(
        external_id=external_id,
        name="Pay P.S.",
        url="https://example.com/offer",
        logo_url="https://example.com/logo.png",
        site_name="Pay.Ps",
    )


def _orm_offer(*, external_id: int = 344) -> OfferModel:
    return OfferModel(
        id=_OFFER_ID,
        external_id=external_id,
        name="Pay P.S.",
        url="https://example.com/offer",
        logo_url="https://example.com/logo.png",
        site_name="Pay.Ps",
    )


@pytest.mark.asyncio
async def test_save_persists_offer_and_returns_id() -> None:
    session = MagicMock()
    saved_model: OfferModel | None = None

    def capture_add(model: OfferModel) -> None:
        nonlocal saved_model
        saved_model = model

    async def flush_side_effect() -> None:
        assert saved_model is not None
        saved_model.id = _OFFER_ID

    session.add.side_effect = capture_add
    session.flush = AsyncMock(side_effect=flush_side_effect)
    repository = OfferRepository(session=session)

    result_id = await repository.save(_domain_offer())

    assert result_id == _OFFER_ID
    assert saved_model is not None
    assert saved_model.external_id == 344
    session.add.assert_called_once()
    session.flush.assert_awaited_once()


@pytest.mark.asyncio
async def test_get_by_id_returns_domain_model() -> None:
    session = MagicMock()
    model = _orm_offer()
    session.get = AsyncMock(return_value=model)
    repository = OfferRepository(session=session)

    result = await repository.get_by_id(_OFFER_ID)

    assert result is not None
    assert result.id == _OFFER_ID
    assert result.external_id == 344
    session.get.assert_awaited_once()


@pytest.mark.asyncio
async def test_get_by_id_returns_none_when_missing() -> None:
    session = MagicMock()
    session.get = AsyncMock(return_value=None)
    repository = OfferRepository(session=session)

    result = await repository.get_by_id(_OFFER_ID)

    assert result is None


@pytest.mark.asyncio
async def test_get_by_external_id_returns_domain_model() -> None:
    session = MagicMock()
    execute_result = MagicMock()
    execute_result.scalar_one_or_none.return_value = _orm_offer()
    session.execute = AsyncMock(return_value=execute_result)
    repository = OfferRepository(session=session)

    result = await repository.get_by_external_id(344)

    assert result is not None
    assert result.external_id == 344
    assert result.name == "Pay P.S."
    session.execute.assert_awaited_once()


@pytest.mark.asyncio
async def test_get_by_external_id_returns_none_when_missing() -> None:
    session = MagicMock()
    execute_result = MagicMock()
    execute_result.scalar_one_or_none.return_value = None
    session.execute = AsyncMock(return_value=execute_result)
    repository = OfferRepository(session=session)

    result = await repository.get_by_external_id(999)

    assert result is None


@pytest.mark.asyncio
async def test_list_all_returns_all_offers_and_total() -> None:
    session = MagicMock()
    list_result = MagicMock()
    list_result.scalars.return_value.all.return_value = [_orm_offer(), _orm_offer(external_id=719)]
    session.execute = AsyncMock(return_value=list_result)
    session.scalar = AsyncMock(return_value=2)
    repository = OfferRepository(session=session)

    items, total = await repository.list_all(limit=10, offset=0)

    assert len(items) == 2
    assert total == 2
    assert items[0].external_id == 344
    assert items[1].external_id == 719
