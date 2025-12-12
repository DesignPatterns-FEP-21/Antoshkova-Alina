"""FastAPI application entry point."""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware

from app.core import settings, logger
from app.db import db
from app.weather import WeatherAPI, WeatherStation
from app.tasks import task_scheduler
from app.api.routes import router, set_components


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager."""
    logger.info("=" * 50)
    logger.info("🌿 Starting Smart Day Planner")
    logger.info("=" * 50)
    
    # Connect to MongoDB
    db.connect()
    
    # Initialize components
    weather_api = WeatherAPI()
    weather_station = WeatherStation(weather_api)
    
    # Set components in routes
    set_components(weather_station)
    
    # Setup scheduler (but don't start automatic checks yet)
    task_scheduler.set_weather_station(weather_station)
    
    logger.info("✅ Application started successfully")
    logger.info("ℹ️  Users must register/login to use the service")
    
    yield
    
    # Shutdown
    logger.info("Shutting down Smart Day Planner")
    task_scheduler.stop()
    db.disconnect()
    logger.info("Application stopped")


# Create FastAPI app
app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description=settings.api_description,
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router, prefix="/api", tags=["API"])

# Setup static files and templates
app.mount("/static", StaticFiles(directory="app/frontend/static"), name="static")
templates = Jinja2Templates(directory="app/frontend/templates")


@app.get("/", response_class=HTMLResponse, tags=["Frontend"])
async def serve_frontend(request: Request):
    """Serve the main frontend page."""
    return templates.TemplateResponse("index.html", {"request": request})


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level=settings.log_level.lower()
    )