from uuid import UUID

from sqlalchemy import CheckConstraint, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.persistence.database import Base


class ShowcaseOffer(Base):
    __tablename__ = "showcase_offers"

    showcase_id: Mapped[UUID] = mapped_column(ForeignKey("showcases.id", ondelete="CASCADE"), primary_key=True)
    offer_id: Mapped[UUID] = mapped_column(ForeignKey("offers.id", ondelete="CASCADE"), primary_key=True)
    sort_order: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    __table_args__ = (CheckConstraint("sort_order >= 0", name="ck_showcase_offers_sort_order_positive"),)
