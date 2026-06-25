"""
FastAPI application entry point for the Dish Management Dashboard.

Configures CORS, includes the dishes API router, creates database tables
on startup, and auto-seeds the database with initial dish data.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import engine, Base, SessionLocal
from app.api.dishes import router as dishes_router
from app.seed import seed_dishes

# Import model so it registers with Base.metadata
from app.models.dish import Dish  # noqa: F401


settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create all database tables on startup and seed initial data."""
    Base.metadata.create_all(bind=engine)

    # Auto-seed dishes if the table is empty
    db = SessionLocal()
    try:
        count = seed_dishes(db)
        if count > 0:
            print(f"[OK] Seeded {count} dishes into the database.")
        else:
            print("[INFO] Dishes table already has data, skipping seed.")
    finally:
        db.close()

    yield


app = FastAPI(
    title="Dish Management API",
    description="API for managing and displaying dish information with real-time updates",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS middleware — allow the Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the dishes router (REST + WebSocket)
app.include_router(dishes_router)


@app.get("/")
def root():
    """Root endpoint with API info."""
    return {
        "name": "Dish Management API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "dishes": "/api/dishes",
            "toggle": "/api/dishes/{dishId}/toggle",
            "websocket": "/ws",
        },
    }


@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "healthy"}
