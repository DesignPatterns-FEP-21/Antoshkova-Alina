"""Pytest configuration and fixtures."""

import pytest
from datetime import datetime
from unittest.mock import Mock, MagicMock
import mongomock

from app.db.models import Weather, Activity, DayPlan, UserPreferences
from app.weather.weather_api import WeatherAPI
from app.weather.weather_station import WeatherStation
from app.planner.day_planner import DayPlanner
from app.planner.strategies import (
    SunnyWeatherStrategy,
    RainyWeatherStrategy,
    CloudyWeatherStrategy,
    SnowyWeatherStrategy
)


# ============================================================================
# Database Fixtures
# ============================================================================

@pytest.fixture
def mock_mongo_client():
    """Mock MongoDB client using mongomock."""
    return mongomock.MongoClient()


@pytest.fixture
def mock_db(mock_mongo_client):
    """Mock database instance."""
    return mock_mongo_client["test_day_planner"]


# ============================================================================
# Weather Fixtures
# ============================================================================

@pytest.fixture
def sample_weather_clear():
    """Sample clear weather data."""
    return Weather(
        condition="Clear",
        temperature=22.5,
        humidity=65,
        wind_speed=3.2,
        description="clear sky"
    )


@pytest.fixture
def sample_weather_rain():
    """Sample rainy weather data."""
    return Weather(
        condition="Rain",
        temperature=12.5,
        humidity=85,
        wind_speed=5.1,
        description="moderate rain"
    )


@pytest.fixture
def sample_weather_snow():
    """Sample snowy weather data."""
    return Weather(
        condition="Snow",
        temperature=-2.0,
        humidity=90,
        wind_speed=4.5,
        description="light snow"
    )


@pytest.fixture
def mock_weather_api_response():
    """Mock OpenWeatherMap API response."""
    return {
        "weather": [
            {
                "main": "Clear",
                "description": "clear sky"
            }
        ],
        "main": {
            "temp": 22.5,
            "humidity": 65
        },
        "wind": {
            "speed": 3.2
        }
    }


# ============================================================================
# Activity Fixtures
# ============================================================================

@pytest.fixture
def sample_activities_outdoor():
    """Sample outdoor activities."""
    return [
        Activity(name="Hiking", type="outdoor", priority=1, duration_minutes=180),
        Activity(name="Cycling", type="outdoor", priority=1, duration_minutes=120),
        Activity(name="Picnic", type="outdoor", priority=2, duration_minutes=90)
    ]


@pytest.fixture
def sample_activities_indoor():
    """Sample indoor activities."""
    return [
        Activity(name="Housework", type="indoor", priority=3, duration_minutes=120),
        Activity(name="Studying", type="productive", priority=2, duration_minutes=90),
        Activity(name="Reading", type="relaxation", priority=2, duration_minutes=60)
    ]


# ============================================================================
# Plan Fixtures
# ============================================================================

@pytest.fixture
def sample_plan(sample_weather_clear, sample_activities_outdoor):
    """Sample day plan."""
    return DayPlan(
        date=datetime(2025, 11, 22, 10, 0, 0),
        location="Lviv",
        weather=sample_weather_clear,
        activities=sample_activities_outdoor,
        user_id="test_user"
    )


# ============================================================================
# Preferences Fixtures
# ============================================================================

@pytest.fixture
def sample_preferences_default():
    """Default user preferences."""
    return UserPreferences(
        user_id="test_user",
        preferred_types=["outdoor", "productive"],
        avoid_types=[],
        working_hours={"start": 9, "end": 17},
        weekend_mode=True,
        intensity_level="moderate"
    )


@pytest.fixture
def sample_preferences_no_sport():
    """User preferences avoiding sports."""
    return UserPreferences(
        user_id="test_user",
        preferred_types=["indoor", "relaxation"],
        avoid_types=["sport"],
        working_hours={"start": 9, "end": 17},
        weekend_mode=True,
        intensity_level="low"
    )


# ============================================================================
# Component Fixtures
# ============================================================================

@pytest.fixture
def mock_weather_api(mocker):
    """Mock WeatherAPI."""
    mock = mocker.Mock(spec=WeatherAPI)
    return mock


@pytest.fixture
def weather_station(mock_weather_api):
    """WeatherStation instance with mocked API."""
    return WeatherStation(mock_weather_api)


@pytest.fixture
def day_planner():
    """DayPlanner instance."""
    return DayPlanner(user_id="test_user")


@pytest.fixture
def strategies():
    """All strategy instances."""
    return {
        "sunny": SunnyWeatherStrategy(),
        "rainy": RainyWeatherStrategy(),
        "cloudy": CloudyWeatherStrategy(),
        "snowy": SnowyWeatherStrategy()
    }