from typing import Annotated

from dependency_injector.wiring import inject
from fastapi import APIRouter, Depends, Path

from app.application.commands import GetShowcaseCommand, ListOffersCommand
from app.application.services import OfferService, ShowcaseService
from app.domain.exceptions import EntityNotFoundError
from app.infrastructure.persistence.sqlalchemy_unit_of_work import SqlAlchemyUnitOfWork
from app.interfaces.api.dependencies.uow import get_uow
from app.interfaces.api.schemas import PublicShowcaseOutDto

router = APIRouter(prefix="/public/showcase", tags=["Public API"])


@router.get(
    "/{slug}",
    response_model=PublicShowcaseOutDto,
    summary="Получить витрину",
    description="Возвращает витрину по ее slug вместе со списком офферов.",
)
@inject
async def get_public_showcase(
    slug: Annotated[str, Path(description="Slug витрины")],
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
) -> PublicShowcaseOutDto:
    """Получить настройки витрины и офферы для рендера на фронтенде."""

    showcase_service = ShowcaseService(repository=uow.showcases)
    offer_service = OfferService(repository=uow.offers)

    showcase = await showcase_service.get_by_slug(GetShowcaseCommand(slug=slug))
    if not showcase:
        raise EntityNotFoundError(
            message="Витрина не найдена",
            code="SHOWCASE_NOT_FOUND",
        )

    if showcase.offer_ids:
        offers, _ = await offer_service.list_offers(ListOffersCommand(ids=showcase.offer_ids, limit=1000))
        # Сортируем офферы в том же порядке, в котором они привязаны к витрине
        offer_map = {o.id: o for o in offers}
        offers = [offer_map[oid] for oid in showcase.offer_ids if oid in offer_map]
    else:
        offers = []

    return PublicShowcaseOutDto.from_domain(showcase=showcase, offers=offers)
