from contextlib import asynccontextmanager
from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.config import get_settings
from app.database import _get_session_factory, dispose_engine

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await dispose_engine()


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501", "http://frontend:8501"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    db_healthy = False
    try:
        factory = _get_session_factory()
        async with factory() as session:
            await session.execute(text("SELECT 1"))
            db_healthy = True
    except Exception:
        pass

    return {
        "status": "healthy" if db_healthy else "degraded",
        "database": "connected" if db_healthy else "disconnected",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


# --- Router includes (added as routers are implemented) ---
from app.routers import data, aws, analysis, chat, dummy  # noqa: E402

app.include_router(data.router, prefix=settings.api_v1_prefix + "/data", tags=["Data"])
app.include_router(aws.router, prefix=settings.api_v1_prefix + "/aws", tags=["AWS"])
app.include_router(analysis.router, prefix=settings.api_v1_prefix + "/analysis", tags=["Analysis"])
app.include_router(chat.router, prefix=settings.api_v1_prefix + "/chat", tags=["Chat"])
app.include_router(dummy.router, prefix=settings.api_v1_prefix + "/dummy", tags=["Dummy"])
