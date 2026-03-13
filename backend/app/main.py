from fastapi import FastAPI

from app.api.routes.chat import router as chat_router
from app.api.routes.health import router as health_router
from app.core.cors import setup_cors


def create_app() -> FastAPI:
    app = FastAPI(title="AI Digital Twin API")

    setup_cors(app)

    app.include_router(health_router)
    app.include_router(chat_router)

    return app

app = create_app()