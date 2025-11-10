from fastapi import FastAPI
from .routers import health, scenarios
from .config import settings
from .database import engine, Base
import asyncio

app = FastAPI(title="TX AI → Energy Impact", version="0.1.0")

# Include routers
app.include_router(health.router)
app.include_router(scenarios.router)

@app.on_event("startup")
async def on_startup():
    # Create tables on startup (simple dev approach; switch to Alembic for prod)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/")
async def root():
    return {"app": app.title, "env": settings.app_env}
