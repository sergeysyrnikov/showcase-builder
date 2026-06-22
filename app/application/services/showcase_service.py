from app.application.services.showcase_commands import GetShowcaseCommand, ListShowcasesCommand
from app.domain.interfaces.repository.showcase_repository import IShowcaseRepository
from app.domain.models.showcase import Showcase


class ShowcaseService:
    def __init__(self, repository: IShowcaseRepository) -> None:
        self._repository = repository

    async def get_by_slug(self, command: GetShowcaseCommand) -> Showcase | None:
        return await self._repository.get_by_slug(command.slug)

    async def list_showcases(self, command: ListShowcasesCommand) -> tuple[list[Showcase], int]:
        showcases, total = await self._repository.list_all(limit=command.limit, offset=command.offset)
        return list(showcases), total
