from .config import PRIVACY_URL

def esc(s: str | None) -> str:
    s = s or ""
    return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def welcome_text() -> str:
    return (
        "Добро пожаловать в <b>Colizeum Щёлковский</b>! 💜\n\n"
        f"Используя этого бота, ты соглашаешься на обработку персональных данных. "
        f"Подробнее: <a href=\"{PRIVACY_URL}\">Политика конфиденциальности</a>.\n\n"
        "Для использования бота необходимо зарегистрироваться.\n"
        "Хорошей игры! 🎮🔥"
    )

ASK_NAME_TEXT = "Как тебя зовут?"

ASK_PHONE_TEXT = (
    "Теперь напиши или отправь контакт с номером телефона, "
    "на который у тебя привязан аккаунт в клубе.\n\n"
)

def reg_ok_text(name: str | None, phone: str | None) -> str:
    return (
        f"Готово! ✅\n\n<b>Имя:</b> {esc(name)}\n<b>Телефон:</b> {esc(phone)}\n\n"
        "Можешь пользоваться меню ниже."
    )

MENU_TEXT = "Главное меню"

def settings_text(name: str | None, phone: str | None) -> str:
    return (
        "⚙️ <b>Настройки</b>\n\n"
        f"<b>Имя:</b> {esc(name) if name else '—'}\n"
        f"<b>Телефон:</b> {esc(phone) if phone else '—'}"
    )

CHANGE_PHONE_TEXT = (
    "Введи новый номер телефона или отправь контакт.\n\n"
)

PLACEHOLDER_TEXT = (
    "Раздел в разработке 🚧\n\n"
    "Илюха уже варит код в котле. Совсем скоро здесь всё заработает!"
)
