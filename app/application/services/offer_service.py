from dataclasses import asdict

import httpx

from app.application.commands import (
    CreateOfferCommand,
    DeleteOfferCommand,
    ImportOfferCommand,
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

    async def import_from_widgetmarket(self, command: ImportOfferCommand) -> Offer:
        async with httpx.AsyncClient() as client:
            # Widgetmarket API uses ?id= for widget ID. We fetch a known widget (e.g. 3) to get the list of offers.
            response = await client.get("https://widgetmarket.ru/?id=3")
            if response.status_code != 200:
                raise ValueError(f"Ошибка при обращении к Widgetmarket: {response.status_code}")
            data = response.json()

        offers_data = data.get("widgetInfo", {}).get("offers", [])
        if not offers_data:
            raise ValueError("В Widgetmarket не найдено ни одного оффера")

        offer_data = next((o for o in offers_data if o.get("id") == command.external_id), None)
        if not offer_data:
            raise ValueError(f"Оффер с ID {command.external_id} не найден в Widgetmarket")

        create_cmd = CreateOfferCommand(
            external_id=offer_data.get("id"),
            name=offer_data.get("name", "Unknown"),
            url=offer_data.get("url", ""),
            logo_url=offer_data.get("logoUrl", ""),
            rounded_logo_url=offer_data.get("roundedLogoUrl"),
            site_name=offer_data.get("siteName", "Unknown"),
        )

        # Parse fields
        for field in offer_data.get("fields", []):
            key = field.get("key", "").lower()
            val = field.get("value", "")
            if not val:
                continue

            try:
                if "ставка от" in key or "rate" in key:
                    create_cmd.rate_from = float(val.replace(",", "."))
                elif "ставка до" in key:
                    create_cmd.rate_to = float(val.replace(",", ".").replace("%", ""))
                elif "сумма от" in key or "amount" in key:
                    create_cmd.amount_from = float(val.replace(" ", ""))
                elif "сумма до" in key:
                    create_cmd.amount_to = float(val.replace(" ", ""))
                elif "срок от" in key or "term" in key:
                    create_cmd.term_from = int(val.replace(" ", ""))
                elif "срок до" in key:
                    create_cmd.term_to = int(val.replace(" ", ""))
                elif "возраст от" in key or "age" in key:
                    create_cmd.age_from = int(val.replace(" ", ""))
                elif "возраст до" in key:
                    create_cmd.age_to = int(val.replace(" ", ""))
                elif "одобрение" in key or "approval" in key:
                    create_cmd.approval_rate = str(val)
                elif "юр" in key or "legal" in key:
                    create_cmd.legal_name = str(val)
                elif "инн" in key or "inn" in key:
                    create_cmd.inn = str(val)
                elif "утп" in key or "usp" in key:
                    create_cmd.usp = str(val)
            except (ValueError, TypeError):
                pass

        # Check if offer already exists
        existing = await self._repository.get_by_external_id(create_cmd.external_id)
        if existing and existing.id:
            patch_cmd = PatchOfferCommand(
                id=existing.id, **{k: v for k, v in asdict(create_cmd).items() if k != "external_id"}
            )
            return await self.patch(patch_cmd)

        return await self.create(create_cmd)
