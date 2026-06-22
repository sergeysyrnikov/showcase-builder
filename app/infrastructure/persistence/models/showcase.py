from sqlalchemy import Index, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.constants.field_lengths import DOMAIN_MAX_LENGTH, SLUG_MAX_LENGTH, URL_MAX_LENGTH
from app.domain.models.showcase import Showcase as DomainShowcase
from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import DomainMappingMixin, PrimaryKeyMixin


class Showcase(Base, PrimaryKeyMixin, DomainMappingMixin[DomainShowcase]):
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

    __table_args__ = (
        Index("ix_showcases_slug", "slug"),
        Index("ix_showcases_tracking_domain", "tracking_domain"),
    )
