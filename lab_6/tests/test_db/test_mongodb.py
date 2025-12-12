"""Tests for MongoDB module."""

import pytest
from datetime import datetime
from unittest.mock import Mock, patch

from app.db.mongodb import MongoDB


class TestMongoDB:
    """Test MongoDB operations."""
    
    @pytest.fixture
    def mongodb(self, mock_db):
        """MongoDB instance with mock database."""
        db = MongoDB()
        db.db = mock_db
        return db
    
    def test_save_plan(self, mongodb, sample_plan):
        """Test saving a plan to database."""
        plan_dict = sample_plan.model_dump()
        plan_dict['date'] = plan_dict['date'].isoformat()
        plan_dict['created_at'] = plan_dict['created_at'].isoformat()
        
        plan_id = mongodb.save_plan(plan_dict)
        
        assert plan_id is not None
        
        # Verify plan was saved
        saved_plan = mongodb.plans.find_one({"_id": plan_id})
        assert saved_plan is not None
        assert saved_plan["location"] == "Lviv"
    
    def test_get_latest_plan(self, mongodb, sample_plan):
        """Test retrieving latest plan."""
        # Save multiple plans
        plan_dict = sample_plan.model_dump()
        plan_dict['date'] = plan_dict['date'].isoformat()
        plan_dict['created_at'] = plan_dict['created_at'].isoformat()
        
        mongodb.save_plan(plan_dict)
        
        # Get latest
        latest = mongodb.get_latest_plan("test_user")
        
        assert latest is not None
        assert latest["user_id"] == "test_user"
    
    def test_get_latest_plan_no_plans(self, mongodb):
        """Test getting latest plan when none exist."""
        latest = mongodb.get_latest_plan("nonexistent_user")
        
        assert latest is None
    
    def test_save_preferences(self, mongodb, sample_preferences_default):
        """Test saving user preferences."""
        prefs_dict = sample_preferences_default.model_dump()
        
        result = mongodb.save_preferences(prefs_dict)
        
        assert result is True
        
        # Verify saved
        saved = mongodb.preferences.find_one({"user_id": "test_user"})
        assert saved is not None
        assert "outdoor" in saved["preferred_types"]
    
    def test_get_preferences(self, mongodb, sample_preferences_default):
        """Test retrieving user preferences."""
        prefs_dict = sample_preferences_default.model_dump()
        mongodb.save_preferences(prefs_dict)
        
        retrieved = mongodb.get_preferences("test_user")
        
        assert retrieved is not None
        assert retrieved["user_id"] == "test_user"
        assert "outdoor" in retrieved["preferred_types"]
    
    def test_get_preferences_not_found(self, mongodb):
        """Test getting preferences for non-existent user."""
        prefs = mongodb.get_preferences("nonexistent_user")
        
        assert prefs is None
    
    def test_get_plans_history(self, mongodb, sample_plan):
        """Test retrieving plans history."""
        # Save multiple plans
        for i in range(5):
            plan_dict = sample_plan.model_dump()
            plan_dict['date'] = datetime(2025, 11, 22, 10 + i, 0, 0).isoformat()
            plan_dict['created_at'] = datetime.now().isoformat()
            mongodb.save_plan(plan_dict)
        
        # Get history
        history = mongodb.get_plans_history("test_user", limit=3)
        
        assert len(history) == 3
    
    def test_save_weather_history(self, mongodb, sample_weather_clear):
        """Test saving weather history."""
        weather_dict = sample_weather_clear.model_dump()
        weather_dict['location'] = "Lviv"
        
        mongodb.save_weather_history(weather_dict)
        
        # Verify saved
        saved = mongodb.weather_history.find_one({"location": "Lviv"})
        assert saved is not None
        assert saved["condition"] == "Clear"