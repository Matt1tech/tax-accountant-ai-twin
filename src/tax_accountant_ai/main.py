from fastapi import FastAPI

from tax_accountant_ai.api.health import router as health_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="Tax Accountant AI Twin",
        description=(
            "A multilingual, jurisdiction-aware RAG API "
            "for evidence-grounded tax information."
        ),
        version="0.1.0",
    )

    app.include_router(health_router)

    return app


app = create_app()