from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

APP_TITLE = "File Organizer"
APP_VERSION = "1.0.0"

HOST = "127.0.0.1"
PORT = 8000

TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"
