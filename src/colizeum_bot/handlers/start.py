# handlers/start.py
from telegram import Update, ReplyKeyboardRemove
from telegram.ext import ContextTypes

from utils.messaging import smart_typing, send_or_edit_root

WELCOME = (
    "Привет! Это Colizeum Щёлковский.\n\n"
    "Выбирай раздел ниже 👇"
)

async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Удаляем команду пользователя (сообщение с /start)
    if update.message:
        try:
            await context.bot.delete_message(chat_id=update.effective_chat.id,
                                             message_id=update.message.message_id)
        except Exception:
            pass

    await smart_typing(context, update.effective_chat.id)

    # Убираем залипшие клавиатуры на всякий случай
    # и показываем твой основной экран
    root_id = context.chat_data.get("root_id")
    root_id = await send_or_edit_root(
        context,
        chat_id=update.effective_chat.id,
        message_id=root_id,
        text=WELCOME,
        reply_markup=ReplyKeyboardRemove(),  # убирает старые одноразовые клавиатуры
        disable_web_page_preview=True,
    )
    context.chat_data["root_id"] = root_id
