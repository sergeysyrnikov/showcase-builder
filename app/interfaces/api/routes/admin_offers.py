from typing import Annotated
from uuid import UUID

from dependency_injector.wiring import inject
from fastapi import APIRouter, Depends, HTTPException, Path, Query, status

from app.application.commands import (
    CreateOfferCommand,
    DeleteOfferCommand,
    ImportOfferCommand,
    ListOffersCommand,
    PatchOfferCommand,
)
from app.application.services.offer_service import OfferService
from app.infrastructure.persistence.sqlalchemy_unit_of_work import SqlAlchemyUnitOfWork
from app.interfaces.api.dependencies.auth import verify_api_key
from app.interfaces.api.dependencies.uow import get_uow
from app.interfaces.api.schemas.offer.offer import (
    ImportOfferInDto,
    ListOffersOutDto,
    OfferInDto,
    OfferOutDto,
    OfferPatchDto,
)

router = APIRouter(prefix="/admin/offers", tags=["Admin Offers"], dependencies=[Depends(verify_api_key)])


@router.get(
    "",
    response_model=ListOffersOutDto,
    summary="Список офферов",
    description="Возвращает список офферов.",
)
@inject
async def list_offers(
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
    limit: Annotated[int, Query(ge=1, le=200, description="Размер страницы")] = 50,
    offset: Annotated[int, Query(ge=0, description="Смещение")] = 0,
) -> ListOffersOutDto:
    """Возвращает список офферов."""
    service = OfferService(repository=uow.offers)
    command = ListOffersCommand(limit=limit, offset=offset)
    items, total = await service.list_offers(command)
    return ListOffersOutDto(items=[OfferOutDto.from_domain(i) for i in items], total=total)


@router.post(
    "/import",
    response_model=OfferOutDto,
    status_code=status.HTTP_201_CREATED,
    summary="Импортировать оффер из Widgetmarket",
    description="Импортирует или обновляет оффер по внешнему ID из Widgetmarket.",
)
async def import_offer(
    body: ImportOfferInDto,
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
) -> OfferOutDto:
    """Импортирует оффер из Widgetmarket."""
    service = OfferService(repository=uow.offers)
    command = ImportOfferCommand(external_id=body.external_id)
    try:
        item = await service.import_from_widgetmarket(command)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Внутренняя ошибка при импорте: {str(e)}",
        )
    return OfferOutDto.from_domain(item)


@router.post(
    "",
    response_model=OfferOutDto,
    status_code=status.HTTP_201_CREATED,
    summary="Создать оффер",
    description="Создает новый оффер.",
)
@inject
async def create_offer(
    body: OfferInDto,
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
) -> OfferOutDto:
    """Создает новый оффер."""
    service = OfferService(repository=uow.offers)
    command = CreateOfferCommand(**body.model_dump())
    item = await service.create(command)
    return OfferOutDto.from_domain(item)


@router.patch(
    "/{offer_id}",
    response_model=OfferOutDto,
    summary="Обновить оффер",
    description="Обновляет оффер по ID.",
)
@inject
async def patch_offer(
    offer_id: Annotated[UUID, Path(description="ID оффера")],
    body: OfferPatchDto,
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
) -> OfferOutDto:
    """Обновляет оффер по ID."""
    service = OfferService(repository=uow.offers)
    command = PatchOfferCommand(id=offer_id, **body.model_dump())
    item = await service.patch(command)
    return OfferOutDto.from_domain(item)


@router.delete(
    "/{offer_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Удалить оффер",
    description="Удаляет оффер по ID.",
)
@inject
async def delete_offer(
    offer_id: Annotated[UUID, Path(description="ID оффера")],
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
) -> None:
    """Удаляет оффер по ID."""
    service = OfferService(repository=uow.offers)
    command = DeleteOfferCommand(id=offer_id)
    await service.delete(command)
