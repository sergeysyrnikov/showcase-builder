from sqlalchemy import BigInteger, Float, Index, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.constants.field_lengths import INN_MAX_LENGTH, NAME_MAX_LENGTH, URL_MAX_LENGTH
from app.domain.models.offer import Offer as DomainOffer
from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import DomainMappingMixin, PrimaryKeyMixin, TimestampsMixin


class Offer(Base, PrimaryKeyMixin, TimestampsMixin, DomainMappingMixin[DomainOffer]):
    __tablename__ = "offers"
    __domain_cls__ = DomainOffer

    external_id: Mapped[int] = mapped_column(BigInteger, nullable=False, unique=True)
    name: Mapped[str] = mapped_column(String(NAME_MAX_LENGTH), nullable=False)
    url: Mapped[str] = mapped_column(String(URL_MAX_LENGTH), nullable=False)
    logo_url: Mapped[str] = mapped_column(String(URL_MAX_LENGTH), nullable=False)
    rounded_logo_url: Mapped[str | None] = mapped_column(String(URL_MAX_LENGTH), nullable=True)
    site_name: Mapped[str] = mapped_column(String(NAME_MAX_LENGTH), nullable=False)

    rate_from: Mapped[float | None] = mapped_column(Float, nullable=True)
    rate_to: Mapped[float | None] = mapped_column(Float, nullable=True)
    amount_from: Mapped[float | None] = mapped_column(Float, nullable=True)
    amount_to: Mapped[float | None] = mapped_column(Float, nullable=True)
    age_from: Mapped[int | None] = mapped_column(Integer, nullable=True)
    age_to: Mapped[int | None] = mapped_column(Integer, nullable=True)
    term_from: Mapped[int | None] = mapped_column(Integer, nullable=True)
    term_to: Mapped[int | None] = mapped_column(Integer, nullable=True)

    usp: Mapped[str | None] = mapped_column(String, nullable=True)
    approval_rate: Mapped[str | None] = mapped_column(String, nullable=True)
    legal_name: Mapped[str | None] = mapped_column(String, nullable=True)
    inn: Mapped[str | None] = mapped_column(String(INN_MAX_LENGTH), nullable=True)

    __table_args__ = (Index("ix_offers_external_id", "external_id"),)
