from ..app import bot
from ..db import get_user, upsert_user
from ..states import S_WELCOME, S_ASK_NAME, S_MENU, S_SETTINGS, S_CHANGE_PHONE
from ..texts import (
    welcome_text, ASK_NAME_TEXT, MENU_TEXT, settings_text,
    CHANGE_PHONE_TEXT, PLACEHOLDER_TEXT
)
from ..keyboards.inline import kb_welcome, kb_back, kb_menu, kb_settings, kb_back_to_settings
from ..services.root_message import ensure_root_message, edit_root
from ..services.contact_kb import enforce_no_contact_keyboard, show_contact_keyboard_silent

@bot.callback_query_handler(func=lambda c: True)
def on_cb(c):
    tg_id = c.from_user.id
    user = get_user(tg_id)
    msg_id, user = ensure_root_message(user, c.message.chat.id, tg_id)

    data = c.data or ""

    if data.startswith("back:"):
        target = data.split(":", 1)[1]
        if target == "WELCOME":
            upsert_user(tg_id, state=S_WELCOME)
            enforce_no_contact_keyboard(S_WELCOME, c.message.chat.id, tg_id)
            edit_root(c.message.chat.id, msg_id, welcome_text(), kb_welcome())
        elif target == "ASK_NAME":
            upsert_user(tg_id, state=S_ASK_NAME)
            enforce_no_contact_keyboard(S_ASK_NAME, c.message.chat.id, tg_id)
            edit_root(c.message.chat.id, msg_id, ASK_NAME_TEXT, kb_back("WELCOME"))
        elif target == "MENU":
            upsert_user(tg_id, state=S_MENU)
            enforce_no_contact_keyboard(S_MENU, c.message.chat.id, tg_id)
            edit_root(c.message.chat.id, msg_id, MENU_TEXT, kb_menu())
        elif target == "SETTINGS":
            upsert_user(tg_id, state=S_SETTINGS)
            enforce_no_contact_keyboard(S_SETTINGS, c.message.chat.id, tg_id)
            user = get_user(tg_id)
            edit_root(c.message.chat.id, msg_id, settings_text(user["name"], user["phone"]), kb_settings())
        bot.answer_callback_query(c.id)
        return

    if data == "continue":
        upsert_user(tg_id, state=S_ASK_NAME)
        enforce_no_contact_keyboard(S_ASK_NAME, c.message.chat.id, tg_id)
        edit_root(c.message.chat.id, msg_id, ASK_NAME_TEXT, kb_back("WELCOME"))
        bot.answer_callback_query(c.id)
        return

    if data == "menu":
        upsert_user(tg_id, state=S_MENU)
        enforce_no_contact_keyboard(S_MENU, c.message.chat.id, tg_id)
        edit_root(c.message.chat.id, msg_id, MENU_TEXT, kb_menu())
        bot.answer_callback_query(c.id)
        return

    if data == "settings":
        upsert_user(tg_id, state=S_SETTINGS)
        enforce_no_contact_keyboard(S_SETTINGS, c.message.chat.id, tg_id)
        user = get_user(tg_id)
        edit_root(c.message.chat.id, msg_id, settings_text(user["name"], user["phone"]), kb_settings())
        bot.answer_callback_query(c.id)
        return

    if data == "change_phone":
        upsert_user(tg_id, state=S_CHANGE_PHONE)
        edit_root(c.message.chat.id, msg_id, CHANGE_PHONE_TEXT, kb_back_to_settings())
        show_contact_keyboard_silent(c.message.chat.id, tg_id)
        bot.answer_callback_query(c.id)
        return

    if data in ("send_admin", "tournament", "actions"):
        upsert_user(tg_id, state=S_MENU)
        enforce_no_contact_keyboard(S_MENU, c.message.chat.id, tg_id)
        edit_root(c.message.chat.id, msg_id, PLACEHOLDER_TEXT, kb_back("MENU"))
        bot.answer_callback_query(c.id, text="Раздел скоро будет доступен")
        return

    bot.answer_callback_query(c.id)
