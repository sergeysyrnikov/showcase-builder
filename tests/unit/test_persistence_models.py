from uuid import UUID

from app.domain.models.offer import Offer as DomainOffer
from app.domain.models.showcase import Showcase as DomainShowcase
from app.infrastructure.persistence.models.offer import Offer as OfferModel
from app.infrastructure.persistence.models.showcase import Showcase as ShowcaseModel

_SHOWCASE_ID = UUID("11111111-1111-1111-1111-111111111111")
_OFFER_ID = UUID("22222222-2222-2222-2222-222222222221")


def test_showcase_orm_to_domain_roundtrip() -> None:
    domain_in = DomainShowcase(
        id=_SHOWCASE_ID,
        slug="demo",
        tracking_domain="track.example.com",
        color_site_background="#ffffff",
        text_title="Подбор займов",
        image_banner_desktop="https://example.com/banner.png",
        offer_ids=[],
    )
    orm = ShowcaseModel.from_domain(domain_in)
    domain_out = orm.to_domain()

    assert domain_out == domain_in


def test_showcase_from_domain_omits_none_primary_key() -> None:
    domain = DomainShowcase(slug="new-showcase", text_title="Title")
    orm = ShowcaseModel.from_domain(domain)

    assert orm.slug == "new-showcase"
    assert orm.text_title == "Title"
    assert orm.id is None


def test_showcase_to_domain_after_assigned_id() -> None:
    domain = DomainShowcase(slug="fresh", text_subtitle="Subtitle", offer_ids=[])
    orm = ShowcaseModel.from_domain(domain)
    orm.id = _SHOWCASE_ID

    domain_out = orm.to_domain()

    assert domain_out.id == _SHOWCASE_ID
    assert domain_out.slug == "fresh"
    assert domain_out.text_subtitle == "Subtitle"


def test_offer_orm_to_domain_roundtrip() -> None:
    domain_in = DomainOffer(
        id=_OFFER_ID,
        external_id=344,
        name="Pay P.S.",
        url="https://example.com/offer",
        logo_url="https://example.com/logo.png",
        site_name="Pay.Ps",
        rate_from=0.5,
        amount_to=30_000.0,
        age_from=18,
        term_to=365,
        usp="Быстрое одобрение",
        inn="1234567890",
    )
    orm = OfferModel.from_domain(domain_in)
    domain_out = orm.to_domain()

    assert domain_out == domain_in


def test_offer_from_domain_omits_none_primary_key() -> None:
    domain = DomainOffer(
        external_id=719,
        name="Offer",
        url="https://example.com",
        logo_url="https://example.com/logo.png",
        site_name="Site",
    )
    orm = OfferModel.from_domain(domain)

    assert orm.external_id == 719
    assert orm.name == "Offer"
    assert orm.id is None
