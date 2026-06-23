from typing import Self
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.core.constants.field_lengths import DOMAIN_MAX_LENGTH, SLUG_MAX_LENGTH, URL_MAX_LENGTH
from app.domain.models.showcase import Showcase


class ShowcaseInDto(BaseModel):
    """Схема создания витрины."""

    slug: str = Field(max_length=SLUG_MAX_LENGTH, description="Уникальный URL slug витрины")
    tracking_domain: str | None = Field(default=None, max_length=DOMAIN_MAX_LENGTH, description="Трекинг домен")

    design_id: str | None = Field(default=None, description="ID дизайна")
    color_site_background: str | None = Field(default=None, description="Цвет фона сайта")
    color_widget_background: str | None = Field(default=None, description="Цвет фона виджета")
    color_text_blocks: str | None = Field(default=None, description="Цвет текста")
    color_offers_background: str | None = Field(default=None, description="Цвет фона карточек офферов")
    color_offers_text: str | None = Field(default=None, description="Цвет текста карточек")
    color_usp_background: str | None = Field(default=None, description="Цвет фона УТП")
    color_usp_text: str | None = Field(default=None, description="Цвет текста УТП")
    color_button_background: str | None = Field(default=None, description="Цвет фона кнопки")
    color_button_text: str | None = Field(default=None, description="Цвет текста кнопки")

    font_family: str | None = Field(default=None, description="Шрифт")
    text_title: str | None = Field(default=None, description="Заголовок")
    text_subtitle: str | None = Field(default=None, description="Подзаголовок")
    text_button: str | None = Field(default=None, description="Текст на кнопке")

    image_banner_desktop: str | None = Field(
        default=None,
        max_length=URL_MAX_LENGTH,
        description="URL изображения баннера для десктопа",
    )
    image_banner_mobile: str | None = Field(
        default=None,
        max_length=URL_MAX_LENGTH,
        description="URL изображения баннера для мобильных устройств",
    )

    custom_head_code: str | None = Field(default=None, description="Кастомный код в <head>")
    custom_body_code: str | None = Field(default=None, description="Кастомный код в <body>")

    offer_ids: list[UUID] | None = Field(default=None, description="Список ID офферов")


class ShowcasePatchDto(BaseModel):
    """Схема редактирования витрины."""

    slug: str | None = Field(default=None, max_length=SLUG_MAX_LENGTH, description="Уникальный URL slug витрины")
    tracking_domain: str | None = Field(default=None, max_length=DOMAIN_MAX_LENGTH, description="Трекинг домен")

    design_id: str | None = Field(default=None, description="ID дизайна")
    color_site_background: str | None = Field(default=None, description="Цвет фона сайта")
    color_widget_background: str | None = Field(default=None, description="Цвет фона виджета")
    color_text_blocks: str | None = Field(default=None, description="Цвет текста")
    color_offers_background: str | None = Field(default=None, description="Цвет фона карточек офферов")
    color_offers_text: str | None = Field(default=None, description="Цвет текста карточек")
    color_usp_background: str | None = Field(default=None, description="Цвет фона УТП")
    color_usp_text: str | None = Field(default=None, description="Цвет текста УТП")
    color_button_background: str | None = Field(default=None, description="Цвет фона кнопки")
    color_button_text: str | None = Field(default=None, description="Цвет текста кнопки")

    font_family: str | None = Field(default=None, description="Шрифт")
    text_title: str | None = Field(default=None, description="Заголовок")
    text_subtitle: str | None = Field(default=None, description="Подзаголовок")
    text_button: str | None = Field(default=None, description="Текст на кнопке")

    image_banner_desktop: str | None = Field(
        default=None,
        max_length=URL_MAX_LENGTH,
        description="URL изображения баннера для десктопа",
    )
    image_banner_mobile: str | None = Field(
        default=None,
        max_length=URL_MAX_LENGTH,
        description="URL изображения баннера для мобильных устройств",
    )

    custom_head_code: str | None = Field(default=None, description="Кастомный код в <head>")
    custom_body_code: str | None = Field(default=None, description="Кастомный код в <body>")

    offer_ids: list[UUID] | None = Field(default=None, description="Список ID офферов")


class ShowcaseOutDto(BaseModel):
    """Схема ответа для витрины."""

    id: UUID = Field(description="ID витрины")
    slug: str = Field(max_length=SLUG_MAX_LENGTH, description="Уникальный URL slug витрины")
    tracking_domain: str | None = Field(default=None, max_length=DOMAIN_MAX_LENGTH, description="Трекинг домен")

    design_id: str | None = Field(default=None, description="ID дизайна")
    color_site_background: str | None = Field(default=None, description="Цвет фона сайта")
    color_widget_background: str | None = Field(default=None, description="Цвет фона виджета")
    color_text_blocks: str | None = Field(default=None, description="Цвет текста")
    color_offers_background: str | None = Field(default=None, description="Цвет фона карточек офферов")
    color_offers_text: str | None = Field(default=None, description="Цвет текста карточек")
    color_usp_background: str | None = Field(default=None, description="Цвет фона УТП")
    color_usp_text: str | None = Field(default=None, description="Цвет текста УТП")
    color_button_background: str | None = Field(default=None, description="Цвет фона кнопки")
    color_button_text: str | None = Field(default=None, description="Цвет текста кнопки")

    font_family: str | None = Field(default=None, description="Шрифт")
    text_title: str | None = Field(default=None, description="Заголовок")
    text_subtitle: str | None = Field(default=None, description="Подзаголовок")
    text_button: str | None = Field(default=None, description="Текст на кнопке")

    image_banner_desktop: str | None = Field(
        default=None,
        max_length=URL_MAX_LENGTH,
        description="URL изображения баннера для десктопа",
    )
    image_banner_mobile: str | None = Field(
        default=None,
        max_length=URL_MAX_LENGTH,
        description="URL изображения баннера для мобильных устройств",
    )

    custom_head_code: str | None = Field(default=None, description="Кастомный код в <head>")
    custom_body_code: str | None = Field(default=None, description="Кастомный код в <body>")

    offer_ids: list[UUID] | None = Field(default=None, description="Список ID офферов")

    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def from_domain(cls, domain_model: Showcase) -> Self:
        return cls.model_validate(domain_model)


class ListShowcasesOutDto(BaseModel):
    """Схема ответа для списка витрин."""

    items: list[ShowcaseOutDto] = Field(description="Список витрин")
    total: int = Field(description="Общее количество витрин")
