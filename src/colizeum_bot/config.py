import os
from datetime import datetime, UTC
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = (os.getenv("BOT_TOKEN") or "").strip()
PRIVACY_URL = (os.getenv("PRIVACY_URL") or "https://example.com/privacy").strip()
CHANNEL_URL = (os.getenv("CHANNEL_URL") or "").strip()
DISABLE_SINGLE_INSTANCE = (os.getenv("DISABLE_SINGLE_INSTANCE") or "0").strip() == "1"

if not BOT_TOKEN:
    raise SystemExit("❌ BOT_TOKEN не задан в .env")

DOT = "·"  # короткий символ для тех-сообщений (не пусто для Telegram)

def now_iso() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")
