from fastapi import FastAPI

from app.api import health, monitors


def create_app() -> FastAPI:
    app = FastAPI(title="PulseWatch API")

    app.include_router(health.router)
    app.include_router(monitors.router)

    return app


app = create_app()
