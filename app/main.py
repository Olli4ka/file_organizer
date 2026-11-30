from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.routes import router
from app.core.config import APP_TITLE, APP_VERSION, STATIC_DIR

app = FastAPI(
    title=APP_TITLE,
    version=APP_VERSION,
)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

app.include_router(router)
