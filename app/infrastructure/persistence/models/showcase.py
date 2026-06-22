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

    @property
    def offer_ids(self) -> list[UUID]:
        if "showcase_offers" in self.__dict__:
            return [so.offer_id for so in self.showcase_offers]
        return []

    def to_domain(self) -> DomainShowcase:
        return super().to_domain()

    @classmethod
    def from_domain(cls, domain_obj: DomainShowcase) -> "Showcase":
        # Remove offer_ids before passing to ORM constructor
        kwargs = {}
        converters = cls.__from_domain_converters__
        pk_attrs = cls._orm_primary_key_attribute_names()

        for field_name in cls._domain_field_names():
            if field_name == "offer_ids":
                continue

            value = getattr(domain_obj, field_name)
            if value is None and (field_name in pk_attrs or field_name in {"created_at", "updated_at"}):
                continue
            converter = converters.get(field_name)
            if converter is not None:
                value = converter(value)
            kwargs[field_name] = value

        return cls(**kwargs)
