"""FastAPI application factory."""

from fastapi import FastAPI

from src.api.routers.health import router as health_router


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="ClaudeCodeProject",
        description="A Python project scaffolded with Claude Code",
        version="0.1.0",
    )
    app.include_router(health_router)
    return app


app = create_app()
