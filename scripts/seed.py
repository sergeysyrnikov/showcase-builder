import asyncio
import uuid

from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from app.core.config.settings import settings
from app.infrastructure.persistence.models.offer import Offer
from app.infrastructure.persistence.models.showcase import Showcase
from app.infrastructure.persistence.models.showcase_offers import ShowcaseOffer


async def run_seed() -> None:
    print("Running database seed...")
    engine = create_async_engine(str(settings.db.dsn))
    session_factory = async_sessionmaker(engine, expire_on_commit=False)

    async with session_factory() as session:
        # Seed Showcase
        showcase_data = {
            "id": uuid.UUID("11111111-1111-1111-1111-111111111111"),
            "slug": "demo",
            "tracking_domain": "pxl.leads.su",
            "text_title": "Подбор займов онлайн",
            "text_subtitle": "Лучшие предложения от проверенных МФО",
            "text_button": "Получить деньги",
            "color_site_background": "#f5f7f9",
            "color_button_background": "#28a745",
            "color_button_text": "#ffffff",
            "image_banner_desktop": "https://dummyimage.com/1200x400/f3f4f6/a1a1aa.png?text=Desktop+Banner",
            "image_banner_mobile": "https://dummyimage.com/600x400/f3f4f6/a1a1aa.png?text=Mobile+Banner",
            "custom_head_code": "<!-- Demo Head Code -->",
            "custom_body_code": "<!-- Demo Body Code -->",
        }

        stmt_showcase = insert(Showcase).values(**showcase_data)
        stmt_showcase = stmt_showcase.on_conflict_do_update(
            index_elements=["slug"], set_={k: v for k, v in showcase_data.items() if k != "slug"}
        )
        await session.execute(stmt_showcase)

        # Seed Offers
        offers_data = [
            {
                "id": uuid.UUID("22222222-2222-2222-2222-222222222221"),
                "external_id": 344,
                "name": "Pay P.S.",
                "url": (
                    "https://pxl.leads.su/aff_c?aff_id=125442&pltfm_id=1163718"
                    "&offer_id=344&erid=2W5zFHrMVNY&sys_sub1=3&sys_sub4=popup_offers"
                    "&sys_sub5=widget-market2"
                ),
                "logo_url": "https://logo.s3lds.ru/offers/344/logo/",
                "rounded_logo_url": "https://logo.s3lds.ru//offers/344/additional_logo/344.svg",
                "site_name": "Pay.Ps",
                "amount_from": 3000,
                "amount_to": 15000,
                "term_from": 5,
                "term_to": 180,
                "rate_from": 0.8,
                "usp": "Первый займ бесплатно",
            },
            {
                "id": uuid.UUID("22222222-2222-2222-2222-222222222222"),
                "external_id": 719,
                "name": "Creditter",
                "url": (
                    "https://pxl.leads.su/aff_c?aff_id=125442&pltfm_id=1163718"
                    "&offer_id=719&erid=2W5zFFxZkfi&sys_sub1=3&sys_sub4=popup_offers"
                    "&sys_sub5=widget-market2"
                ),
                "logo_url": "https://logo.s3lds.ru/offers/719/logo/",
                "rounded_logo_url": "https://logo.s3lds.ru//offers/719/additional_logo/9628.svg",
                "site_name": "Creditter",
                "amount_from": 2000,
                "amount_to": 20000,
                "term_from": 5,
                "term_to": 30,
                "rate_from": 0.8,
                "usp": "Получение онлайн",
            },
        ]

        for o_data in offers_data:
            stmt_offer = insert(Offer).values(**o_data)
            stmt_offer = stmt_offer.on_conflict_do_update(
                index_elements=["external_id"], set_={k: v for k, v in o_data.items() if k != "external_id"}
            )
            await session.execute(stmt_offer)

        # Seed ShowcaseOffers (link offers to showcase)
        showcase_offers_data = [
            {"showcase_id": showcase_data["id"], "offer_id": offers_data[0]["id"], "sort_order": 0},
            {"showcase_id": showcase_data["id"], "offer_id": offers_data[1]["id"], "sort_order": 1},
        ]

        for so_data in showcase_offers_data:
            stmt_so = insert(ShowcaseOffer).values(**so_data)
            stmt_so = stmt_so.on_conflict_do_update(
                index_elements=["showcase_id", "offer_id"], set_={"sort_order": so_data["sort_order"]}
            )
            await session.execute(stmt_so)

        await session.commit()

    await engine.dispose()
    print("Seed completed.")


if __name__ == "__main__":
    asyncio.run(run_seed())
