# handlers/trash.py
from telegram import Update
from telegram.ext import ContextTypes

async def delete_user_commands_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Удаляем любую команду (/, /help, /menu и т.п.) от пользователя в личке
    if update.message:
        try:
            await context.bot.delete_message(update.effective_chat.id, update.message.message_id)
        except Exception:
            pass
