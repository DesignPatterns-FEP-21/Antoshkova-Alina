"""Tests for DayPlanner module."""

import pytest
from unittest.mock import Mock, patch
from datetime import datetime

from app.planner.day_planner import DayPlanner
from app.planner.strategies import SunnyWeatherStrategy, RainyWeatherStrategy


class TestDayPlanner:
    """Test DayPlanner (Context + Observer)."""
    
    def test_day_planner_initialization(self, day_planner):
        """Test DayPlanner initialization."""
        assert day_planner.user_id == "test_user"
        assert day_planner.strategy is None
        assert day_planner.current_plan is None
        assert len(day_planner.strategies) == 8  # All weather conditions
    
    def test_set_strategy_clear_weather(self, day_planner):
        """Test setting strategy for clear weather."""
        day_planner.set_strategy("Clear")
        
        assert isinstance(day_planner.strategy, SunnyWeatherStrategy)
    
    def test_set_strategy_rainy_weather(self, day_planner):
        """Test setting strategy for rainy weather."""
        day_planner.set_strategy("Rain")
        
        assert isinstance(day_planner.strategy, RainyWeatherStrategy)
    
    def test_set_strategy_unknown_weather(self, day_planner):
        """Test setting strategy for unknown weather defaults to cloudy."""
        day_planner.set_strategy("UnknownWeather")
        
        assert day_planner.strategy is not None  # Should default
    
    @patch('app.planner.day_planner.db')
    def test_generate_plan(self, mock_db, day_planner, sample_weather_clear):
        """Test generating a day plan."""
        mock_db.get_preferences.return_value = None
        mock_db.save_plan.return_value = "mock_id"
        
        plan = day_planner.generate_plan(sample_weather_clear, "Lviv")
        
        assert plan is not None
        assert plan.location == "Lviv"
        assert plan.weather == sample_weather_clear
        assert len(plan.activities) > 0
        assert plan.user_id == "test_user"
        
        # Verify plan was saved
        mock_db.save_plan.assert_called_once()
    
    @patch('app.planner.day_planner.db')
    def test_generate_plan_with_preferences(self, mock_db, day_planner, 
                                          sample_weather_clear, sample_preferences_default):
        """Test generating plan with user preferences."""
        mock_db.get_preferences.return_value = sample_preferences_default.model_dump()
        mock_db.save_plan.return_value = "mock_id"
        
        plan = day_planner.generate_plan(sample_weather_clear, "Lviv")
        
        # Activities should respect preferences
        activity_types = [a.type for a in plan.activities]
        # Preferred types should appear
        assert any(t in sample_preferences_default.preferred_types for t in activity_types)
    
    @patch('app.planner.day_planner.db')
    def test_update_weather_changed(self, mock_db, day_planner, 
                                   sample_weather_clear, sample_weather_rain):
        """Test Observer update when weather changes."""
        mock_db.get_preferences.return_value = None
        mock_db.save_plan.return_value = "mock_id"
        
        # Set initial plan
        day_planner.generate_plan(sample_weather_clear, "Lviv")
        initial_activities = [a.name for a in day_planner.current_plan.activities]
        
        # Weather changed
        day_planner.update(sample_weather_rain, "Lviv")
        new_activities = [a.name for a in day_planner.current_plan.activities]
        
        # Activities should be different
        assert initial_activities != new_activities
        assert day_planner.current_plan.weather == sample_weather_rain
    
    @patch('app.planner.day_planner.db')
    def test_update_first_time(self, mock_db, day_planner, sample_weather_clear):
        """Test Observer update for first plan generation."""
        mock_db.get_preferences.return_value = None
        mock_db.save_plan.return_value = "mock_id"
        
        assert day_planner.current_plan is None
        
        day_planner.update(sample_weather_clear, "Lviv")
        
        assert day_planner.current_plan is not None
        assert day_planner.current_plan.location == "Lviv"
    
    @patch('app.planner.day_planner.db')
    def test_get_current_plan_from_memory(self, mock_db, day_planner, sample_weather_clear):
        """Test getting current plan from memory."""
        mock_db.get_preferences.return_value = None
        mock_db.save_plan.return_value = "mock_id"
        
        day_planner.generate_plan(sample_weather_clear, "Lviv")
        
        plan = day_planner.get_current_plan()
        
        assert plan is not None
        assert plan.location == "Lviv"
    
    @patch('app.planner.day_planner.db')
    def test_get_current_plan_from_database(self, mock_db, day_planner):
        """Test getting current plan from database when not in memory."""
        mock_db.get_latest_plan.return_value = {
            "date": "2025-11-22T10:00:00",
            "location": "Lviv",
            "weather": {
                "condition": "Clear",
                "temperature": 20.0
            },
            "activities": [
                {"name": "Hiking", "type": "outdoor", "priority": 1}
            ],
            "user_id": "test_user",
            "created_at": "2025-11-22T10:00:00"
        }
        
        plan = day_planner.get_current_plan()
        
        assert plan is not None
        assert plan.location == "Lviv"
        mock_db.get_latest_plan.assert_called_once_with("test_user")
    
    @patch('app.planner.day_planner.db')
    def test_get_plans_history(self, mock_db, day_planner):
        """Test getting plans history."""
        mock_history = [
            {"date": "2025-11-22", "location": "Lviv"},
            {"date": "2025-11-21", "location": "Kyiv"}
        ]
        mock_db.get_plans_history.return_value = mock_history
        
        history = day_planner.get_plans_history(limit=10)
        
        assert len(history) == 2
        mock_db.get_plans_history.assert_called_once_with("test_user", 10)