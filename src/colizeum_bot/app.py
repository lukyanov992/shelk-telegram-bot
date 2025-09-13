from telegram.ext import Application, CommandHandler, MessageHandler, filters
from handlers.start import start_handler
from handlers.trash import delete_user_commands_handler

application = Application.builder().token(BOT_TOKEN).build()

# /start
application.add_handler(CommandHandler("start", start_handler))

# (опционально) удалять вообще все команды пользователя в ЛС:
application.add_handler(MessageHandler(filters.COMMAND & filters.ChatType.PRIVATE, delete_user_commands_handler))