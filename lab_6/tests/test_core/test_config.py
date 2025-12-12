"""Tests for configuration module."""

import pytest
from pydantic import ValidationError

from app.core.config import Settings


class TestSettings:
    """Test Settings configuration."""
    
    def test_settings_default_values(self):
        """Test default configuration values."""
        settings = Settings(
            mongodb_url="mongodb://localhost:27017",
            openweather_api_key="test_key"
        )
        
        assert settings.mongodb_url == "mongodb://localhost:27017"
        assert settings.mongodb_db_name == "day_planner"
        assert settings.default_city == "Lviv"
        assert settings.log_level == "INFO"
        assert settings.weather_check_interval == 1800
    
    def test_settings_custom_values(self):
        """Test custom configuration values."""
        settings = Settings(
            mongodb_url="mongodb://custom:27017",
            mongodb_db_name="custom_db",
            openweather_api_key="custom_key",
            default_city="Kyiv",
            log_level="DEBUG",
            weather_check_interval=3600
        )
        
        assert settings.mongodb_url == "mongodb://custom:27017"
        assert settings.mongodb_db_name == "custom_db"
        assert settings.default_city == "Kyiv"
        assert settings.log_level == "DEBUG"
        assert settings.weather_check_interval == 3600
    
    def test_settings_missing_required_field(self):
        """Test that missing required fields raise validation error."""
        with pytest.raises(ValidationError):
            Settings(mongodb_url="mongodb://localhost:27017")