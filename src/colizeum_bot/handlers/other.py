from ..app import bot
from ..db import get_user, upsert_user
from ..states import S_MENU
from ..texts import MENU_TEXT
from ..keyboards.inline import kb_menu
from ..services.root_message import ensure_root_message, edit_root
from ..services.contact_kb import enforce_no_contact_keyboard, safe_delete

@bot.message_handler(func=lambda m: True, content_types=["photo", "sticker", "video", "document", "audio", "voice"])
def other(m):
    tg_id = m.from_user.id
    user = get_user(tg_id)
    msg_id, user = ensure_root_message(user, m.chat.id, tg_id)
    safe_delete(m.chat.id, m.message_id)
    enforce_no_contact_keyboard(S_MENU, m.chat.id, tg_id)
    upsert_user(tg_id, state=S_MENU)
    edit_root(m.chat.id, msg_id, MENU_TEXT, kb_menu())
