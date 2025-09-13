from ..app import bot
from ..db import get_user, upsert_user, log_action, normalize_phone
from ..states import S_ASK_NAME, S_ASK_PHONE, S_CHANGE_PHONE, S_MENU
from ..texts import (
    ASK_NAME_TEXT, ASK_PHONE_TEXT, reg_ok_text, MENU_TEXT, settings_text, CHANGE_PHONE_TEXT
)
from ..keyboards.inline import kb_back, kb_menu, kb_settings
from ..services.root_message import ensure_root_message, edit_root
from ..services.contact_kb import enforce_no_contact_keyboard, show_contact_keyboard_silent, safe_delete, hide_contact_keyboard

def _valid_name(name: str) -> bool:
    name = (name or "").strip()
    return 2 <= len(name) <= 64

@bot.message_handler(content_types=["text", "contact"])
def handle_text_or_contact(m):
    tg_id = m.from_user.id
    user = get_user(tg_id)
    msg_id, user = ensure_root_message(user, m.chat.id, tg_id)
    state = user["state"]

    # одно сообщение: удаляем любые тексты юзера
    if m.content_type == "text":
        safe_delete(m.chat.id, m.message_id)

    # шаг: имя
    if state == S_ASK_NAME and m.content_type == "text":
        name = (m.text or "").strip()
        if not _valid_name(name):
            enforce_no_contact_keyboard(S_ASK_NAME, m.chat.id, tg_id)
            edit_root(m.chat.id, msg_id,
                      "Имя слишком короткое/длинное. Введи от 2 до 64 символов.\n\n" + ASK_NAME_TEXT,
                      kb_back("WELCOME"))
            return
        upsert_user(tg_id, name=name, state=S_ASK_PHONE)
        edit_root(m.chat.id, msg_id, ASK_PHONE_TEXT, kb_back("ASK_NAME"))
        show_contact_keyboard_silent(m.chat.id, tg_id)
        log_action(tg_id, "set_name", name)
        return

    # шаг: телефон / смена телефона
    if state in (S_ASK_PHONE, S_CHANGE_PHONE):
        phone_val = None
        if m.content_type == "contact" and getattr(m, "contact", None) and m.contact.phone_number:
            phone_val = normalize_phone(m.contact.phone_number)
        elif m.content_type == "text":
            phone_val = normalize_phone(m.text)

        # сообщение с контактом — удаляем после чтения
        if m.content_type == "contact":
            safe_delete(m.chat.id, m.message_id)

        if not phone_val:
            back_target = "ASK_NAME" if state == S_ASK_PHONE else "SETTINGS"
            edit_root(m.chat.id, msg_id,
                      "Не получилось распознать номер. Проверь формат и попробуй снова.\n\n"
                      + (ASK_PHONE_TEXT if state == S_ASK_PHONE else CHANGE_PHONE_TEXT),
                      kb_back(back_target))
            return

        upsert_user(tg_id, phone=phone_val)
        hide_contact_keyboard(m.chat.id, tg_id)

        if state == S_ASK_PHONE:
            upsert_user(tg_id, state=S_MENU)
            u = get_user(tg_id)
            edit_root(m.chat.id, msg_id, reg_ok_text(u["name"], u["phone"]), kb_menu())
            log_action(tg_id, "set_phone", phone_val)
            return
        else:
            upsert_user(tg_id, state="SETTINGS")
            u = get_user(tg_id)
            edit_root(m.chat.id, msg_id,
                      f"Готово! ✅ Телефон обновлён: <b>{(u['phone'] or '').replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')}</b>",
                      kb_settings())
            log_action(tg_id, "change_phone", phone_val)
            return

    # иное — скрыть клавиатуру и вернуть меню
    enforce_no_contact_keyboard(S_MENU, m.chat.id, tg_id)
    upsert_user(tg_id, state=S_MENU)
    edit_root(m.chat.id, msg_id, "Главное меню", kb_menu())
