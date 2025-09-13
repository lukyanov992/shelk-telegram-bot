import os, json, atexit
from datetime import datetime, UTC
import psutil
from ..config import DISABLE_SINGLE_INSTANCE

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
LOCK_PATH = os.path.join(BASE_DIR, "colizeum_bot.lock")

def _write_lock():
    with open(LOCK_PATH, "w", encoding="utf-8") as f:
        json.dump({"pid": os.getpid(), "started_at": datetime.now(UTC).isoformat()}, f)

def _read_lock():
    try:
        with open(LOCK_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None

def _pid_alive(pid: int) -> bool:
    try:
        p = psutil.Process(pid)
        return p.is_running() and p.status() != psutil.STATUS_ZOMBIE
    except Exception:
        return False

def obtain_lock_or_exit():
    if DISABLE_SINGLE_INSTANCE:
        print("⚠️ Single-instance lock отключён (DISABLE_SINGLE_INSTANCE=1)")
        return

    if os.path.exists(LOCK_PATH):
        data = _read_lock() or {}
        old_pid = int(data.get("pid") or 0)
        if old_pid and _pid_alive(old_pid):
            print(f"⚠️ Похоже, бот уже запущен (pid={old_pid}). Выход.")
            raise SystemExit(1)
        # Процесс мёртв — очищаем протухший лок
        try:
            os.remove(LOCK_PATH)
        except Exception:
            pass

    # создаём новый лок
    _write_lock()

def _cleanup_lock():
    try:
        if os.path.exists(LOCK_PATH):
            os.remove(LOCK_PATH)
    except Exception:
        pass

atexit.register(_cleanup_lock)
