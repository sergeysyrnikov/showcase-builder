from app.application.services.offer_commands import ListOffersCommand
from app.domain.interfaces.repository.offer_repository import IOfferRepository
from app.domain.models.offer import Offer


class OfferService:
    def __init__(self, repository: IOfferRepository) -> None:
        self._repository = repository

    async def list_offers(self, command: ListOffersCommand) -> tuple[list[Offer], int]:
        # В MVP загружаем все офферы
        offers, total = await self._repository.list_all()

        # Ручная пагинация в памяти для MVP
        paginated_offers = list(offers)[command.offset : command.offset + command.limit]
        return paginated_offers, total
