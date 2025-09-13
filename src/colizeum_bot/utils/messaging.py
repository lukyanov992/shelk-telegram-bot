from telegram import ChatAction
from telegram.error import BadRequest, TimedOut
import asyncio

async def smart_typing(context, chat_id, seconds: float = 0.8):
    try:
        await context.bot.send_chat_action(chat_id=chat_id, action=ChatAction.TYPING)
        if seconds > 0:
            await asyncio.sleep(seconds)
    except Exception:
        pass

async def send_or_edit_root(context, chat_id: int, message_id: int | None, text: str, **kwargs):
    """
    Никогда не шлёт '.' / пустые.
    Если есть message_id — пытается отредактировать; иначе — отправляет новое.
    Игнорирует 'message is not modified'.
    """
    text = (text or "").strip()
    if not text or text in {".", "…"}:
        # Ничего не отправляем.
        return message_id

    try:
        if message_id:
            try:
                await context.bot.edit_message_text(chat_id=chat_id, message_id=message_id, text=text, **kwargs)
                return message_id
            except BadRequest as e:
                # Например: Message is not modified — просто игнорируем
                if "not modified" in str(e).lower():
                    return message_id
                # Если root-сообщение удалили — пришлём новое
        msg = await context.bot.send_message(chat_id=chat_id, text=text, **kwargs)
        return msg.message_id
    except (BadRequest, TimedOut):
        return message_id