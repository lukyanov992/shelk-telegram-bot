from __future__ import annotations

from telebot.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from ..app import bot
from ..config import DOT

# tg_id -> message_id тех-сообщения, к которому привязана reply-клавиатура (request_contact).
# Наличие записи означает, что клавиатура АКТИВНА, и повторно её посылать не нужно.
CONTACT_HELPERS: dict[int, int] = {}


def safe_delete(chat_id: int, message_id: int) -> None:
    """Безопасно удаляет сообщение: игнорирует любые ошибки Telegram API."""
    try:
        bot.delete_message(chat_id, message_id)
    except Exception:
        pass


def show_contact_keyboard_silent(chat_id: int, tg_id: int) -> None:
    """
    Показать кнопку «📱 Поделиться номером» исключительно на шагах ввода телефона.
    Идемпотентно: если уже показана — ничего не делаем (не шлём «точки» повторно).
    Привязываем клавиатуру к тех-сообщению с коротким не-пустым текстом DOT.
    """
    # Уже активна — не спамим повторно
    if tg_id in CONTACT_HELPERS:
        return

    kb = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    kb.add(KeyboardButton("📱 Поделиться номером", request_contact=True))

    msg = bot.send_message(
        chat_id,
        DOT,                    # не пусто для API, визуально практически не заметно
        reply_markup=kb,
        disable_notification=True
    )
    CONTACT_HELPERS[tg_id] = msg.message_id


def hide_contact_keyboard(chat_id: int, tg_id: int) -> None:
    """
    Насильно скрыть клавиатуру, ТОЛЬКО если она активна:
      1) отправляем одно тех-сообщение с ReplyKeyboardRemove и сразу удаляем его;
      2) удаляем исходное тех-сообщение с кнопкой request_contact.
    Если клавиатура не активна — не посылаем remove и не шлём лишние сообщения.
    """
    mid = CONTACT_HELPERS.pop(tg_id, None)
    if mid is None:
        return  # нечего скрывать — избегаем «точек»

    # Снять клавиатуру
    try:
        rm = ReplyKeyboardRemove()
        m = bot.send_message(chat_id, DOT, reply_markup=rm, disable_notification=True)
        safe_delete(chat_id, m.message_id)
    except Exception:
        pass

    # Удалить исходное тех-сообщение с кнопкой
    safe_delete(chat_id, mid)


def enforce_no_contact_keyboard(state: str, chat_id: int, tg_id: int) -> None:
    """
    Защитник «одного сообщения»: во всех состояниях, КРОМЕ ASK_PHONE/CHANGE_PHONE,
    клавиатуры быть не должно. Если она была активна — аккуратно скрываем.
    """
    if state not in ("ASK_PHONE", "CHANGE_PHONE") and tg_id in CONTACT_HELPERS:
        hide_contact_keyboard(chat_id, tg_id)
