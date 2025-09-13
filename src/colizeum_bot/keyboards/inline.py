from telebot import types
from ..config import CHANNEL_URL

def kb_welcome() -> types.InlineKeyboardMarkup:
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("Продолжить", callback_data="continue"))
    return kb

def kb_back(to: str) -> types.InlineKeyboardMarkup:
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("⬅️ Назад", callback_data=f"back:{to}"))
    return kb

def kb_menu() -> types.InlineKeyboardMarkup:
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("📨 Отправить номер администратору", callback_data="send_admin"))
    kb.add(types.InlineKeyboardButton("🏆 Регистрация на турнир", callback_data="tournament"))
    kb.add(types.InlineKeyboardButton("🎁 Акции", callback_data="actions"))
    if CHANNEL_URL:
        kb.add(types.InlineKeyboardButton("➡️ Перейти в канал", url=CHANNEL_URL))
    kb.add(types.InlineKeyboardButton("⚙️ Настройки", callback_data="settings"))
    return kb

def kb_settings() -> types.InlineKeyboardMarkup:
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("📞 Изменить номер телефона", callback_data="change_phone"))
    kb.add(types.InlineKeyboardButton("⬅️ Назад в меню", callback_data="back:MENU"))
    return kb

def kb_back_to_settings() -> types.InlineKeyboardMarkup:
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("⬅️ Назад", callback_data="back:SETTINGS"))
    return kb
