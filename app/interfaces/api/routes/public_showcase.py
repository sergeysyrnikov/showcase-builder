from typing import Annotated

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends, Path

from app.application.services import GetShowcaseCommand, ListOffersCommand, OfferService, ShowcaseService
from app.core.di.containers import Container
from app.domain.exceptions import EntityNotFoundError
from app.infrastructure.persistence.sqlalchemy_unit_of_work import SqlAlchemyUnitOfWork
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
    uow: SqlAlchemyUnitOfWork = Depends(Provide[Container.uow]),
) -> PublicShowcaseOutDto:
    """Получить настройки витрины и офферы для рендера на фронтенде."""

    async with uow:
        showcase_service = ShowcaseService(repository=uow.showcases)
        offer_service = OfferService(repository=uow.offers)

        showcase = await showcase_service.get_by_slug(GetShowcaseCommand(slug=slug))
        if not showcase:
            raise EntityNotFoundError(
                message="Витрина не найдена",
                code="SHOWCASE_NOT_FOUND",
            )

        offers, _ = await offer_service.list_offers(ListOffersCommand())

        return PublicShowcaseOutDto.from_domain(showcase=showcase, offers=offers)
