from unittest.mock import AsyncMock
from uuid import UUID

import pytest

from app.application.commands import GetShowcaseCommand, ListShowcasesCommand
from app.application.services import ShowcaseService
from app.domain.models.showcase import Showcase


def _sample_showcase(*, slug: str = "demo") -> Showcase:
    return Showcase(
        id=UUID("11111111-1111-1111-1111-111111111111"),
        slug=slug,
        text_title="Подбор займов",
    )


@pytest.mark.asyncio
async def test_get_by_slug_returns_showcase() -> None:
    repository = AsyncMock()
    expected = _sample_showcase()
    repository.get_by_slug.return_value = expected
    service = ShowcaseService(repository=repository)

    result = await service.get_by_slug(GetShowcaseCommand(slug="demo"))

    assert result == expected
    repository.get_by_slug.assert_awaited_once_with("demo")


@pytest.mark.asyncio
async def test_get_by_slug_returns_none_when_missing() -> None:
    repository = AsyncMock()
    repository.get_by_slug.return_value = None
    repository.get_by_domain.return_value = None
    service = ShowcaseService(repository=repository)

    result = await service.get_by_slug(GetShowcaseCommand(slug="missing"))

    assert result is None


@pytest.mark.asyncio
async def test_list_showcases_returns_items_and_total() -> None:
    repository = AsyncMock()
    showcases = [_sample_showcase(), _sample_showcase(slug="other")]
    repository.list_all.return_value = (showcases, 2)
    service = ShowcaseService(repository=repository)

    items, total = await service.list_showcases(ListShowcasesCommand(limit=10, offset=0))

    assert items == showcases
    assert total == 2
    repository.list_all.assert_awaited_once_with(limit=10, offset=0)
