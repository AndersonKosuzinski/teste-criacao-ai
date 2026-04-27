from fastapi import FastAPI

from src.sync_api.routers import health_checks, items, perf

app = FastAPI(
    title="API FastAPI Sync",
    description="API base com endpoints síncronos para demonstração e testes.",
)

app.include_router(health_checks.router)
app.include_router(items.router)
app.include_router(perf.router)
