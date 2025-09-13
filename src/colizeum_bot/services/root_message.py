from telebot.apihelper import ApiTelegramException
from ..app import bot
from ..db import upsert_user
from ..texts import welcome_text
from ..keyboards.inline import kb_welcome

def edit_root(chat_id: int, message_id: int, text: str, reply_markup):
    try:
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text=text,
            reply_markup=reply_markup,
            parse_mode="HTML",
            disable_web_page_preview=True
        )
    except ApiTelegramException as e:
        emsg = str(e).lower()
        if "message to edit not found" in emsg:
            msg = bot.send_message(
                chat_id,
                text,
                reply_markup=reply_markup,
                parse_mode="HTML",
                disable_web_page_preview=True
            )
            upsert_user(chat_id, root_message_id=msg.message_id)  # tg_id == chat_id в личке
            return
        if "message is not modified" in emsg:
            return
        raise

def ensure_root_message(user_row, chat_id: int, tg_id: int) -> tuple[int, object]:
    if user_row is None:
        upsert_user(tg_id, state="WELCOME")
        from ..db import get_user
        user_row = get_user(tg_id)

    root_id = user_row["root_message_id"]
    if root_id is None:
        msg = bot.send_message(chat_id, welcome_text(), reply_markup=kb_welcome(), disable_web_page_preview=True)
        upsert_user(tg_id, root_message_id=msg.message_id, state="WELCOME")
        from ..db import get_user
        user_row = get_user(tg_id)
        return msg.message_id, user_row
    return root_id, user_row
