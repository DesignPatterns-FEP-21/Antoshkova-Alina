"""Configuration management using Pydantic settings."""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings."""
    
    # MongoDB
    mongodb_url: str = "mongodb://localhost:27017"
    mongodb_db_name: str = "day_planner"
    
    # OpenWeatherMap API
    openweather_api_key: str
    default_city: str = "Lviv"
    
    # App Settings
    log_level: str = "INFO"
    weather_check_interval: int = 1800  # 30 minutes
    
    # API Settings
    api_title: str = "Smart Day Planner API"
    api_version: str = "1.0.0"
    api_description: str = "Weather-based activity planning system"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()