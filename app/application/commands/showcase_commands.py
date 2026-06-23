from dataclasses import dataclass
from uuid import UUID


@dataclass
class GetShowcaseCommand:
    slug: str


@dataclass
class ListShowcasesCommand:
    limit: int = 100
    offset: int = 0


@dataclass
class CreateShowcaseCommand:
    slug: str
    tracking_domain: str | None = None
    design_id: str | None = None
    color_site_background: str | None = None
    color_widget_background: str | None = None
    color_text_blocks: str | None = None
    color_offers_background: str | None = None
    color_offers_text: str | None = None
    color_usp_background: str | None = None
    color_usp_text: str | None = None
    color_button_background: str | None = None
    color_button_text: str | None = None
    font_family: str | None = None
    text_title: str | None = None
    text_subtitle: str | None = None
    text_button: str | None = None
    image_banner_desktop: str | None = None
    image_banner_mobile: str | None = None
    custom_head_code: str | None = None
    custom_body_code: str | None = None
    offer_ids: list[UUID] | None = None


@dataclass
class PatchShowcaseCommand:
    id: UUID
    slug: str | None = None
    tracking_domain: str | None = None
    design_id: str | None = None
    color_site_background: str | None = None
    color_widget_background: str | None = None
    color_text_blocks: str | None = None
    color_offers_background: str | None = None
    color_offers_text: str | None = None
    color_usp_background: str | None = None
    color_usp_text: str | None = None
    color_button_background: str | None = None
    color_button_text: str | None = None
    font_family: str | None = None
    text_title: str | None = None
    text_subtitle: str | None = None
    text_button: str | None = None
    image_banner_desktop: str | None = None
    image_banner_mobile: str | None = None
    custom_head_code: str | None = None
    custom_body_code: str | None = None
    offer_ids: list[UUID] | None = None


@dataclass
class DeleteShowcaseCommand:
    id: UUID
