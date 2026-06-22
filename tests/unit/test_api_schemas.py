from uuid import UUID

from app.domain.models.offer import Offer
from app.domain.models.showcase import Showcase
from app.interfaces.api.schemas.offer.offer import OfferOutDto
from app.interfaces.api.schemas.showcase.public import PublicShowcaseOutDto
from app.interfaces.api.schemas.showcase.showcase import ShowcaseOutDto

_SHOWCASE_ID = UUID("11111111-1111-1111-1111-111111111111")
_OFFER_ID = UUID("22222222-2222-2222-2222-222222222221")


def test_showcase_out_dto_from_domain() -> None:
    showcase = Showcase(
        id=_SHOWCASE_ID,
        slug="demo",
        color_site_background="#f5f5f5",
        text_title="Подбор займов",
        text_button="Получить деньги",
    )

    dto = ShowcaseOutDto.from_domain(showcase)

    assert dto.id == _SHOWCASE_ID
    assert dto.slug == "demo"
    assert dto.color_site_background == "#f5f5f5"
    assert dto.text_title == "Подбор займов"
    assert dto.text_button == "Получить деньги"


def test_offer_out_dto_from_domain() -> None:
    offer = Offer(
        id=_OFFER_ID,
        external_id=344,
        name="Pay P.S.",
        url="https://example.com/offer",
        logo_url="https://example.com/logo.png",
        site_name="Pay.Ps",
        rate_from=0.1,
        amount_to=50_000.0,
        usp="Одобрение за 5 минут",
    )

    dto = OfferOutDto.from_domain(offer)

    assert dto.id == _OFFER_ID
    assert dto.external_id == 344
    assert dto.name == "Pay P.S."
    assert dto.rate_from == 0.1
    assert dto.amount_to == 50_000.0
    assert dto.usp == "Одобрение за 5 минут"


def test_public_showcase_out_dto_from_domain() -> None:
    showcase = Showcase(id=_SHOWCASE_ID, slug="demo", text_title="Подбор займов")
    offer = Offer(
        id=_OFFER_ID,
        external_id=344,
        name="Pay P.S.",
        url="https://example.com/offer",
        logo_url="https://example.com/logo.png",
        site_name="Pay.Ps",
    )

    payload = PublicShowcaseOutDto.from_domain(showcase=showcase, offers=[offer])

    assert payload.showcase.slug == "demo"
    assert len(payload.offers) == 1
    assert payload.offers[0].external_id == 344
