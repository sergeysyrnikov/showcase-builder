from unittest.mock import AsyncMock, MagicMock
from uuid import UUID

import pytest

from app.domain.models.showcase import Showcase as DomainShowcase
from app.infrastructure.persistence.models.showcase import Showcase as ShowcaseModel
from app.infrastructure.persistence.showcase_repository import ShowcaseRepository

_SHOWCASE_ID = UUID("11111111-1111-1111-1111-111111111111")


def _domain_showcase(*, slug: str = "demo", showcase_id: UUID | None = None) -> DomainShowcase:
    return DomainShowcase(
        id=showcase_id,
        slug=slug,
        text_title="Подбор займов",
    )


def _orm_showcase(*, slug: str = "demo") -> ShowcaseModel:
    return ShowcaseModel(
        id=_SHOWCASE_ID,
        slug=slug,
        text_title="Подбор займов",
    )


@pytest.mark.asyncio
async def test_save_persists_showcase_and_returns_id() -> None:
    session = MagicMock()
    saved_model: ShowcaseModel | None = None

    def capture_add(model: ShowcaseModel) -> None:
        nonlocal saved_model
        saved_model = model

    async def flush_side_effect() -> None:
        assert saved_model is not None
        saved_model.id = _SHOWCASE_ID

    session.add.side_effect = capture_add
    session.flush = AsyncMock(side_effect=flush_side_effect)
    repository = ShowcaseRepository(session=session)

    result_id = await repository.save(_domain_showcase())

    assert result_id == _SHOWCASE_ID
    assert saved_model is not None
    assert saved_model.slug == "demo"
    session.add.assert_called_once()
    session.flush.assert_awaited_once()


@pytest.mark.asyncio
async def test_get_by_id_returns_domain_model() -> None:
    session = MagicMock()
    model = _orm_showcase()
    session.get = AsyncMock(return_value=model)
    repository = ShowcaseRepository(session=session)

    result = await repository.get_by_id(_SHOWCASE_ID)

    assert result is not None
    assert result.slug == "demo"
    assert result.id == _SHOWCASE_ID
    session.get.assert_awaited_once_with(ShowcaseModel, _SHOWCASE_ID)


@pytest.mark.asyncio
async def test_get_by_id_returns_none_when_missing() -> None:
    session = MagicMock()
    session.get = AsyncMock(return_value=None)
    repository = ShowcaseRepository(session=session)

    result = await repository.get_by_id(_SHOWCASE_ID)

    assert result is None


@pytest.mark.asyncio
async def test_get_by_slug_returns_domain_model() -> None:
    session = MagicMock()
    execute_result = MagicMock()
    execute_result.scalar_one_or_none.return_value = _orm_showcase()
    session.execute = AsyncMock(return_value=execute_result)
    repository = ShowcaseRepository(session=session)

    result = await repository.get_by_slug("demo")

    assert result is not None
    assert result.slug == "demo"
    session.execute.assert_awaited_once()


@pytest.mark.asyncio
async def test_get_by_slug_returns_none_when_missing() -> None:
    session = MagicMock()
    execute_result = MagicMock()
    execute_result.scalar_one_or_none.return_value = None
    session.execute = AsyncMock(return_value=execute_result)
    repository = ShowcaseRepository(session=session)

    result = await repository.get_by_slug("missing")

    assert result is None


@pytest.mark.asyncio
async def test_list_all_returns_items_and_total() -> None:
    session = MagicMock()
    list_result = MagicMock()
    list_result.scalars.return_value.all.return_value = [_orm_showcase(), _orm_showcase(slug="other")]
    session.execute = AsyncMock(return_value=list_result)
    session.scalar = AsyncMock(return_value=2)
    repository = ShowcaseRepository(session=session)

    items, total = await repository.list_all(limit=10, offset=0)

    assert len(items) == 2
    assert items[0].slug == "demo"
    assert items[1].slug == "other"
    assert total == 2
    session.execute.assert_awaited_once()
    session.scalar.assert_awaited_once()
