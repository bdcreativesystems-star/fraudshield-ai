from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.database.db import Base, engine
from app.routes.api import router as api_router
from app.routes.dashboard import router as dashboard_router

# Project root = folder that contains /app
BASE_DIR = Path(__file__).resolve().parents[1]  # .../fraud-analytics-platform

app = FastAPI(title="Fraud Analytics Demo")

# Create tables
Base.metadata.create_all(bind=engine)

# Templates
templates_dir = BASE_DIR / "app" / "templates"
templates = Jinja2Templates(directory=str(templates_dir))
app.state.templates = templates

# Static (optional, only mount if folder exists)
static_dir = BASE_DIR / "app" / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

# Routes
app.include_router(dashboard_router)
app.include_router(api_router, prefix="/api", tags=["api"])