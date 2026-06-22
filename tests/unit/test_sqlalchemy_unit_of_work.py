from typing import cast
from unittest.mock import AsyncMock, MagicMock

import pytest

from app.infrastructure.persistence.database import DatabaseManager
from app.infrastructure.persistence.offer_repository import OfferRepository
from app.infrastructure.persistence.showcase_repository import ShowcaseRepository
from app.infrastructure.persistence.sqlalchemy_unit_of_work import SqlAlchemyUnitOfWork


@pytest.mark.asyncio
async def test_uow_commits_and_closes_session_on_success() -> None:
    session = AsyncMock()
    db = MagicMock()
    db.session_factory.return_value = session
    uow = SqlAlchemyUnitOfWork(db=cast(DatabaseManager, db))

    async with uow:
        pass

    session.commit.assert_awaited_once()
    session.rollback.assert_not_awaited()
    session.close.assert_awaited_once()


@pytest.mark.asyncio
async def test_uow_rollbacks_and_closes_session_on_error() -> None:
    session = AsyncMock()
    db = MagicMock()
    db.session_factory.return_value = session
    uow = SqlAlchemyUnitOfWork(db=cast(DatabaseManager, db))

    with pytest.raises(RuntimeError, match="boom"):
        async with uow:
            raise RuntimeError("boom")

    session.rollback.assert_awaited_once()
    session.commit.assert_not_awaited()
    session.close.assert_awaited_once()


@pytest.mark.asyncio
async def test_uow_exposes_lazy_repositories_with_shared_session() -> None:
    session = AsyncMock()
    db = MagicMock()
    db.session_factory.return_value = session
    uow = SqlAlchemyUnitOfWork(db=cast(DatabaseManager, db))

    async with uow:
        showcases = uow.showcases
        offers = uow.offers
        showcases_again = uow.showcases

    assert isinstance(showcases, ShowcaseRepository)
    assert isinstance(offers, OfferRepository)
    assert showcases is showcases_again
    assert showcases._session is session
    assert offers._session is session


def test_uow_repositories_raise_when_context_not_active() -> None:
    uow = SqlAlchemyUnitOfWork(db=cast(DatabaseManager, MagicMock()))

    with pytest.raises(RuntimeError, match="Unit of work is not active"):
        _ = uow.showcases

    with pytest.raises(RuntimeError, match="Unit of work is not active"):
        _ = uow.offers
