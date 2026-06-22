from dataclasses import asdict

from app.application.services.offer_commands import (
    CreateOfferCommand,
    DeleteOfferCommand,
    ListOffersCommand,
    PatchOfferCommand,
)
from app.domain.exceptions import EntityNotFoundError
from app.domain.interfaces.repository.offer_repository import IOfferRepository
from app.domain.models.offer import Offer


class OfferService:
    def __init__(self, repository: IOfferRepository) -> None:
        self._repository = repository

    async def list_offers(self, command: ListOffersCommand) -> tuple[list[Offer], int]:
        offers, total = await self._repository.list_all(
            limit=command.limit,
            offset=command.offset,
            ids=command.ids,
        )
        return list(offers), total

    async def create(self, command: CreateOfferCommand) -> Offer:
        offer = Offer(**asdict(command))
        saved_id = await self._repository.save(offer)
        saved = await self._repository.get_by_id(saved_id)
        if not saved:
            raise EntityNotFoundError(f"Offer not found after save: id={saved_id}")
        return saved

    async def patch(self, command: PatchOfferCommand) -> Offer:
        updates = {k: v for k, v in asdict(command).items() if v is not None and k != "id"}
        if not updates:
            saved = await self._repository.get_by_id(command.id)
            if not saved:
                raise EntityNotFoundError(message="Оффер не найден", code="OFFER_NOT_FOUND")
            return saved

        patched = await self._repository.patch_by_id(command.id, **updates)
        if not patched:
            raise EntityNotFoundError(message="Оффер не найден", code="OFFER_NOT_FOUND")
        return patched

    async def delete(self, command: DeleteOfferCommand) -> None:
        deleted = await self._repository.delete_by_id(command.id)
        if not deleted:
            raise EntityNotFoundError(message="Оффер не найден", code="OFFER_NOT_FOUND")
