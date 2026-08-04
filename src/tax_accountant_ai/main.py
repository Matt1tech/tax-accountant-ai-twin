from fastapi import FastAPI

from tax_accountant_ai.api.health import router as health_router
from tax_accountant_ai.api.questions import router as questions_router
from tax_accountant_ai.core.config import settings
from tax_accountant_ai.core.logging import configure_logging, get_logger


def create_app() -> FastAPI:
    configure_logging()
    logger = get_logger(__name__)
    logger.info("Application starting...")
    app = FastAPI(
        title=settings.app_name,
        description=(
            "A multilingual, jurisdiction-aware RAG API "
            "for evidence-grounded tax information."
        ),
        version=settings.app_version,
    )

    app.include_router(health_router)
    app.include_router(questions_router)

    return app


app = create_app()