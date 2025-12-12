"""Tests for activities module."""

import pytest

from app.planner.activities.base import ActivityLibrary
from app.db.models import Activity


class TestActivityLibrary:
    """Test ActivityLibrary."""
    
    def test_hiking_activity(self):
        """Test HIKING activity definition."""
        activity = ActivityLibrary.HIKING
        
        assert activity.name == "Hiking"
        assert activity.type == "outdoor"
        assert activity.priority >= 1
        assert activity.duration_minutes > 0
    
    def test_housework_activity(self):
        """Test HOUSEWORK activity definition."""
        activity = ActivityLibrary.HOUSEWORK
        
        assert activity.name == "Housework"
        assert activity.type == "indoor"
        assert isinstance(activity, Activity)
    
    def test_get_outdoor_activities(self):
        """Test getting all outdoor activities."""
        activities = ActivityLibrary.get_outdoor_activities()
        
        assert len(activities) > 0
        assert all(a.type == "outdoor" for a in activities)
        assert any(a.name == "Hiking" for a in activities)
    
    def test_get_indoor_activities(self):
        """Test getting all indoor activities."""
        activities = ActivityLibrary.get_indoor_activities()
        
        assert len(activities) > 0
        assert all(a.type in ["indoor", "productive", "relaxation"] for a in activities)
    
    def test_get_sport_activities(self):
        """Test getting all sport activities."""
        activities = ActivityLibrary.get_sport_activities()
        
        assert len(activities) > 0
        assert all(a.type == "sport" for a in activities)
    
    def test_get_winter_activities(self):
        """Test getting winter activities."""
        activities = ActivityLibrary.get_winter_activities()
        
        assert len(activities) > 0
        activity_names = [a.name for a in activities]
        assert any("Ski" in name or "Snow" in name for name in activity_names)
    
    def test_get_social_activities(self):
        """Test getting social activities."""
        activities = ActivityLibrary.get_social_activities()
        
        assert len(activities) > 0
        activity_types = [a.type for a in activities]
        assert "social" in activity_types or "outdoor" in activity_types
    
    def test_all_activities_valid(self):
        """Test that all activities are valid Activity instances."""
        all_activities = (
            ActivityLibrary.get_outdoor_activities() +
            ActivityLibrary.get_indoor_activities() +
            ActivityLibrary.get_sport_activities() +
            ActivityLibrary.get_winter_activities()
        )
        
        for activity in all_activities:
            assert isinstance(activity, Activity)
            assert 1 <= activity.priority <= 5
            assert activity.name
            assert activity.type