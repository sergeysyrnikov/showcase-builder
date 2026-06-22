from typing import AsyncGenerator

from dependency_injector.wiring import Provide, inject
from fastapi import Depends

from app.core.di.containers import Container
from app.infrastructure.persistence.sqlalchemy_unit_of_work import SqlAlchemyUnitOfWork


@inject
async def get_uow(
    uow: SqlAlchemyUnitOfWork = Depends(Provide[Container.uow]),
) -> AsyncGenerator[SqlAlchemyUnitOfWork, None]:
    """Provide an active Unit of Work context."""
    async with uow:
        yield uow
