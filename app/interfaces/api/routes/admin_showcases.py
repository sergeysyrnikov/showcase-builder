from typing import Annotated
from uuid import UUID

from dependency_injector.wiring import inject
from fastapi import APIRouter, Depends, Path, Query, status

from app.application.services.showcase_commands import (
    CreateShowcaseCommand,
    DeleteShowcaseCommand,
    ListShowcasesCommand,
    PatchShowcaseCommand,
)
from app.application.services.showcase_service import ShowcaseService
from app.infrastructure.persistence.sqlalchemy_unit_of_work import SqlAlchemyUnitOfWork
from app.interfaces.api.dependencies.auth import verify_api_key
from app.interfaces.api.dependencies.uow import get_uow
from app.interfaces.api.schemas.showcase.showcase import (
    ListShowcasesOutDto,
    ShowcaseInDto,
    ShowcaseOutDto,
    ShowcasePatchDto,
)

router = APIRouter(prefix="/admin/showcases", tags=["Admin Showcases"], dependencies=[Depends(verify_api_key)])


@router.get(
    "",
    response_model=ListShowcasesOutDto,
    summary="Список витрин",
    description="Возвращает список витрин.",
)
@inject
async def list_showcases(
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
    limit: Annotated[int, Query(ge=1, le=200, description="Размер страницы")] = 50,
    offset: Annotated[int, Query(ge=0, description="Смещение")] = 0,
) -> ListShowcasesOutDto:
    """Возвращает список витрин."""
    service = ShowcaseService(repository=uow.showcases)
    command = ListShowcasesCommand(limit=limit, offset=offset)
    items, total = await service.list_showcases(command)
    return ListShowcasesOutDto(items=[ShowcaseOutDto.from_domain(i) for i in items], total=total)


@router.post(
    "",
    response_model=ShowcaseOutDto,
    status_code=status.HTTP_201_CREATED,
    summary="Создать витрину",
    description="Создает новую витрину.",
)
@inject
async def create_showcase(
    body: ShowcaseInDto,
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
) -> ShowcaseOutDto:
    """Создает новую витрину."""
    service = ShowcaseService(repository=uow.showcases)
    command = CreateShowcaseCommand(**body.model_dump())
    item = await service.create(command)
    return ShowcaseOutDto.from_domain(item)


@router.patch(
    "/{showcase_id}",
    response_model=ShowcaseOutDto,
    summary="Обновить витрину",
    description="Обновляет витрину по ID.",
)
@inject
async def patch_showcase(
    showcase_id: Annotated[UUID, Path(description="ID витрины")],
    body: ShowcasePatchDto,
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
) -> ShowcaseOutDto:
    """Обновляет витрину по ID."""
    service = ShowcaseService(repository=uow.showcases)
    command = PatchShowcaseCommand(id=showcase_id, **body.model_dump())
    item = await service.patch(command)
    return ShowcaseOutDto.from_domain(item)


@router.delete(
    "/{showcase_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Удалить витрину",
    description="Удаляет витрину по ID.",
)
@inject
async def delete_showcase(
    showcase_id: Annotated[UUID, Path(description="ID витрины")],
    uow: SqlAlchemyUnitOfWork = Depends(get_uow),
) -> None:
    """Удаляет витрину по ID."""
    service = ShowcaseService(repository=uow.showcases)
    command = DeleteShowcaseCommand(id=showcase_id)
    await service.delete(command)
