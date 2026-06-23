from dataclasses import asdict

from app.application.commands import (
    CreateShowcaseCommand,
    DeleteShowcaseCommand,
    GetShowcaseCommand,
    ListShowcasesCommand,
    PatchShowcaseCommand,
)
from app.domain.exceptions import EntityNotFoundError
from app.domain.interfaces.repository.showcase_repository import IShowcaseRepository
from app.domain.models.showcase import Showcase


class ShowcaseService:
    def __init__(self, repository: IShowcaseRepository) -> None:
        self._repository = repository

    async def get_by_slug(self, command: GetShowcaseCommand) -> Showcase | None:
        showcase = await self._repository.get_by_slug(command.slug)
        if not showcase:
            showcase = await self._repository.get_by_domain(command.slug)
        return showcase

    async def list_showcases(self, command: ListShowcasesCommand) -> tuple[list[Showcase], int]:
        showcases, total = await self._repository.list_all(limit=command.limit, offset=command.offset)
        return list(showcases), total

    async def create(self, command: CreateShowcaseCommand) -> Showcase:
        showcase = Showcase(**asdict(command))
        saved_id = await self._repository.save(showcase)
        saved = await self._repository.get_by_id(saved_id)
        if not saved:
            raise EntityNotFoundError(f"Showcase not found after save: id={saved_id}")
        return saved

    async def patch(self, command: PatchShowcaseCommand) -> Showcase:
        updates = {k: v for k, v in asdict(command).items() if v is not None and k != "id"}
        if not updates:
            saved = await self._repository.get_by_id(command.id)
            if not saved:
                raise EntityNotFoundError(message="Витрина не найдена", code="SHOWCASE_NOT_FOUND")
            return saved

        patched = await self._repository.patch_by_id(command.id, **updates)
        if not patched:
            raise EntityNotFoundError(message="Витрина не найдена", code="SHOWCASE_NOT_FOUND")
        return patched

    async def delete(self, command: DeleteShowcaseCommand) -> None:
        deleted = await self._repository.delete_by_id(command.id)
        if not deleted:
            raise EntityNotFoundError(message="Витрина не найдена", code="SHOWCASE_NOT_FOUND")
