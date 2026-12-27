import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.routes.router import router as api_router


def get_app() -> FastAPI:
    """
    FastAPI app initialization.
    """
    fastapi_app = FastAPI(
        title="Iris classification service",
        version="0.1.0",
        # В продакшене DEBUG=0 (задаётся в docker-compose.yml)
        debug=os.getenv("DEBUG", "1") == "1",
        description="ML service for classifying iris",
    )

    # Разрешённые источники запросов через запятую.
    # По умолчанию "*" (удобно для разработки). В продакшене список пустой:
    # браузер ходит на nginx фронтенда, а тот сам обращается к backend.
    origins = [
        o.strip() for o in os.getenv("CORS_ORIGINS", "*").split(",") if o.strip()
    ]

    fastapi_app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["GET", "POST"],
        allow_headers=["*"],
    )

    fastapi_app.include_router(api_router, prefix="/api")
    return fastapi_app


app = get_app()
