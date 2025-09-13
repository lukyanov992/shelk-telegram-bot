import telebot.apihelper as apihelper
from .app import bot
from .db import init_db
from .services.lock import obtain_lock_or_exit

# важно: импорт обработчиков регистрирует декораторы
from .handlers import *  # noqa

def force_remove_webhook():
    try:
        bot.remove_webhook()
    except Exception:
        pass
    try:
        apihelper.remove_webhook(bot.token, drop_pending_updates=True)
    except Exception:
        pass

def run_polling_forever():
    init_db()
    obtain_lock_or_exit()
    force_remove_webhook()

    import time
    while True:
        try:
            bot.infinity_polling(
                skip_pending=True,
                timeout=60,
                long_polling_timeout=60,
                allowed_updates=[
                    "message", "edited_message",
                    "callback_query", "chat_member", "my_chat_member"
                ],
            )
        except Exception as e:
            print(f"[polling crash] {e}. Перезапуск через 3с…")
            time.sleep(3)
