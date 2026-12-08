from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from aiogram.utils.keyboard import InlineKeyboardBuilder
from database import ANIME_DB


def get_main_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🔥 Популярне аніме"), KeyboardButton(text="🎲 Випадкове аніме")],
            [KeyboardButton(text="ℹ️ Як шукати?")],
        ],
        resize_keyboard=True,
        input_field_placeholder="Введи назву аніме для пошуку...",
    )


def get_catalog_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for anime_id, data in ANIME_DB.items():
        builder.row(
            InlineKeyboardButton(
                text=data["title"],
                callback_data=f"anime:{anime_id}",
            )
        )
    return builder.as_markup()


def get_episodes_keyboard(anime_id: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    anime = ANIME_DB[anime_id]

    if anime.get("anime_url"):
        builder.row(
            InlineKeyboardButton(text="🌐 Сторінка аніме", url=anime["anime_url"])
        )

    for ep_name, ep_url in anime["episodes"].items():
        builder.row(
            InlineKeyboardButton(text=f"▶️ {ep_name}", url=ep_url)
        )

    builder.row(
        InlineKeyboardButton(text="🔙 Назад до каталогу", callback_data="back_to_catalog")
    )
    return builder.as_markup()