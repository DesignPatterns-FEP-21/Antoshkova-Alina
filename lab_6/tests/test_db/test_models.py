"""Tests for database models."""

import pytest
from datetime import datetime
from pydantic import ValidationError

from app.db.models import Weather, Activity, DayPlan, UserPreferences


class TestWeather:
    """Test Weather model."""
    
    def test_weather_creation(self, sample_weather_clear):
        """Test creating a Weather instance."""
        assert sample_weather_clear.condition == "Clear"
        assert sample_weather_clear.temperature == 22.5
        assert sample_weather_clear.humidity == 65
        assert sample_weather_clear.wind_speed == 3.2
    
    def test_weather_optional_fields(self):
        """Test Weather with only required fields."""
        weather = Weather(
            condition="Rain",
            temperature=15.0
        )
        
        assert weather.condition == "Rain"
        assert weather.temperature == 15.0
        assert weather.humidity is None
        assert weather.wind_speed is None
    
    def test_weather_validation_error(self):
        """Test Weather validation fails with invalid data."""
        with pytest.raises(ValidationError):
            Weather(
                condition="Clear"
                # Missing required temperature field
            )


class TestActivity:
    """Test Activity model."""
    
    def test_activity_creation(self):
        """Test creating an Activity instance."""
        activity = Activity(
            name="Hiking",
            type="outdoor",
            priority=1,
            description="Mountain hiking",
            duration_minutes=180
        )
        
        assert activity.name == "Hiking"
        assert activity.type == "outdoor"
        assert activity.priority == 1
        assert activity.description == "Mountain hiking"
        assert activity.duration_minutes == 180
    
    def test_activity_priority_validation(self):
        """Test activity priority must be between 1 and 5."""
        with pytest.raises(ValidationError):
            Activity(
                name="Test",
                type="outdoor",
                priority=6  # Invalid: > 5
            )
        
        with pytest.raises(ValidationError):
            Activity(
                name="Test",
                type="outdoor",
                priority=0  # Invalid: < 1
            )
    
    def test_activity_optional_fields(self):
        """Test Activity with only required fields."""
        activity = Activity(
            name="Walking",
            type="outdoor",
            priority=2
        )
        
        assert activity.description is None
        assert activity.duration_minutes is None


class TestDayPlan:
    """Test DayPlan model."""
    
    def test_plan_creation(self, sample_plan):
        """Test creating a DayPlan instance."""
        assert sample_plan.location == "Lviv"
        assert sample_plan.weather.condition == "Clear"
        assert len(sample_plan.activities) == 3
        assert sample_plan.user_id == "test_user"
    
    def test_plan_serialization(self, sample_plan):
        """Test DayPlan can be serialized to dict."""
        plan_dict = sample_plan.model_dump()
        
        assert isinstance(plan_dict, dict)
        assert plan_dict["location"] == "Lviv"
        assert plan_dict["weather"]["condition"] == "Clear"
        assert len(plan_dict["activities"]) == 3


class TestUserPreferences:
    """Test UserPreferences model."""
    
    def test_preferences_creation(self, sample_preferences_default):
        """Test creating UserPreferences instance."""
        prefs = sample_preferences_default
        
        assert prefs.user_id == "test_user"
        assert "outdoor" in prefs.preferred_types
        assert prefs.weekend_mode is True
        assert prefs.intensity_level == "moderate"
    
    def test_preferences_empty_lists(self):
        """Test preferences with empty preference lists."""
        prefs = UserPreferences(
            user_id="test_user",
            preferred_types=[],
            avoid_types=[],
            weekend_mode=False
        )
        
        assert prefs.preferred_types == []
        assert prefs.avoid_types == []