from typing import Self
from unittest.mock import AsyncMock
from uuid import UUID

import pytest
from fastapi.testclient import TestClient

from app.domain.models.offer import Offer
from app.domain.models.showcase import Showcase


class _FakeUnitOfWork:
    def __init__(self, showcase_repo: AsyncMock, offer_repo: AsyncMock) -> None:
        self._showcase_repo = showcase_repo
        self._offer_repo = offer_repo

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: object, exc: BaseException | None, tb: object) -> None:
        return None

    @property
    def showcases(self) -> AsyncMock:
        return self._showcase_repo

    @property
    def offers(self) -> AsyncMock:
        return self._offer_repo


@pytest.fixture
def public_showcase_uow() -> tuple[_FakeUnitOfWork, AsyncMock, AsyncMock]:
    showcase_repo = AsyncMock()
    offer_repo = AsyncMock()
    uow = _FakeUnitOfWork(showcase_repo=showcase_repo, offer_repo=offer_repo)
    return uow, showcase_repo, offer_repo


def test_get_public_showcase_returns_showcase_with_offers(
    client: TestClient,
    container,
    public_showcase_uow: tuple[_FakeUnitOfWork, AsyncMock, AsyncMock],
) -> None:
    uow, showcase_repo, offer_repo = public_showcase_uow
    showcase_repo.get_by_slug.return_value = Showcase(
        id=UUID("11111111-1111-1111-1111-111111111111"),
        slug="demo",
        text_title="Подбор займов",
        offer_ids=[UUID("22222222-2222-2222-2222-222222222221")],
    )

    offer_repo.list_all.return_value = (
        [
            Offer(
                id=UUID("22222222-2222-2222-2222-222222222221"),
                external_id=344,
                name="Pay P.S.",
                url="https://example.com/offer",
                logo_url="https://example.com/logo.png",
                site_name="Pay.Ps",
            )
        ],
        1,
    )

    with container.uow.override(uow):
        response = client.get("/api/v1/public/showcase/demo")

    assert response.status_code == 200
    payload = response.json()
    assert payload["showcase"]["slug"] == "demo"
    assert payload["showcase"]["text_title"] == "Подбор займов"
    assert len(payload["offers"]) == 1
    assert payload["offers"][0]["external_id"] == 344


def test_get_public_showcase_returns_not_found_when_missing(
    client: TestClient,
    container,
    public_showcase_uow: tuple[_FakeUnitOfWork, AsyncMock, AsyncMock],
) -> None:
    uow, showcase_repo, _offer_repo = public_showcase_uow
    showcase_repo.get_by_slug.return_value = None
    showcase_repo.get_by_domain.return_value = None

    with container.uow.override(uow):
        response = client.get("/api/v1/public/showcase/missing")

    assert response.status_code == 400
    payload = response.json()
    assert payload["error"]["code"] == "SHOWCASE_NOT_FOUND"
