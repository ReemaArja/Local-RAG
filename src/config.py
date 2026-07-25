BASE_URL = "http://127.0.0.1:59384/v1"

API_KEY = "local"

CHAT_MODEL = "Phi-3.5-mini-instruct-openvino-gpu:2"

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "database" / "rag.db"