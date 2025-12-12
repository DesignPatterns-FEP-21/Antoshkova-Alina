"""Database module initialization."""

from .mongodb import db
from .models import (
    Activity,
    Weather,
    UserPreferences,
    DayPlan,
    WeatherUpdate
)

__all__ = [
    "db",
    "Activity",
    "Weather",
    "UserPreferences",
    "DayPlan",
    "WeatherUpdate"
]