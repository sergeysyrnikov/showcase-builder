from uuid import UUID

from sqlalchemy import Index, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.constants.field_lengths import DOMAIN_MAX_LENGTH, SLUG_MAX_LENGTH, URL_MAX_LENGTH
from app.domain.models.showcase import Showcase as DomainShowcase
from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import DomainMappingMixin, PrimaryKeyMixin, TimestampsMixin
from app.infrastructure.persistence.models.showcase_offers import ShowcaseOffer


class Showcase(Base, PrimaryKeyMixin, TimestampsMixin, DomainMappingMixin[DomainShowcase]):
    __tablename__ = "showcases"
    __domain_cls__ = DomainShowcase

    slug: Mapped[str] = mapped_column(String(SLUG_MAX_LENGTH), nullable=False, unique=True)
    tracking_domain: Mapped[str | None] = mapped_column(String(DOMAIN_MAX_LENGTH), nullable=True)

    design_id: Mapped[str | None] = mapped_column(String, nullable=True)
    color_site_background: Mapped[str | None] = mapped_column(String, nullable=True)
    color_widget_background: Mapped[str | None] = mapped_column(String, nullable=True)
    color_text_blocks: Mapped[str | None] = mapped_column(String, nullable=True)
    color_offers_background: Mapped[str | None] = mapped_column(String, nullable=True)
    color_offers_text: Mapped[str | None] = mapped_column(String, nullable=True)
    color_usp_background: Mapped[str | None] = mapped_column(String, nullable=True)
    color_usp_text: Mapped[str | None] = mapped_column(String, nullable=True)
    color_button_background: Mapped[str | None] = mapped_column(String, nullable=True)
    color_button_text: Mapped[str | None] = mapped_column(String, nullable=True)

    font_family: Mapped[str | None] = mapped_column(String, nullable=True)
    text_title: Mapped[str | None] = mapped_column(String, nullable=True)
    text_subtitle: Mapped[str | None] = mapped_column(String, nullable=True)
    text_button: Mapped[str | None] = mapped_column(String, nullable=True)

    image_banner_desktop: Mapped[str | None] = mapped_column(String(URL_MAX_LENGTH), nullable=True)
    image_banner_mobile: Mapped[str | None] = mapped_column(String(URL_MAX_LENGTH), nullable=True)

    custom_head_code: Mapped[str | None] = mapped_column(String, nullable=True)
    custom_body_code: Mapped[str | None] = mapped_column(String, nullable=True)

    showcase_offers: Mapped[list[ShowcaseOffer]] = relationship(
        order_by=ShowcaseOffer.sort_order,
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    __table_args__ = (
        Index("ix_showcases_slug", "slug"),
        Index("ix_showcases_tracking_domain", "tracking_domain"),
    )

    __to_domain_converters__ = {}
    __exclude_from_domain__ = frozenset({"offer_ids"})

    @property
    def offer_ids(self) -> list[UUID]:
        if "showcase_offers" in self.__dict__:
            return [so.offer_id for so in self.showcase_offers]
        return []
