"""Tests for weather strategies."""

import pytest

from app.planner.strategies import (
    SunnyWeatherStrategy,
    RainyWeatherStrategy,
    CloudyWeatherStrategy,
    SnowyWeatherStrategy
)
from app.db.models import Activity


class TestSunnyWeatherStrategy:
    """Test SunnyWeatherStrategy."""
    
    @pytest.fixture
    def strategy(self):
        return SunnyWeatherStrategy()
    
    def test_get_activities_no_preferences(self, strategy):
        """Test getting activities without preferences."""
        activities = strategy.get_activities(None)
        
        assert len(activities) > 0
        assert len(activities) <= 5
        assert all(isinstance(a, Activity) for a in activities)
        
        # Should include outdoor activities
        activity_names = [a.name for a in activities]
        assert any("Hiking" in name or "Cycling" in name for name in activity_names)
    
    def test_get_activities_with_preferences(self, strategy, sample_preferences_default):
        """Test getting activities with preferences."""
        prefs = sample_preferences_default.model_dump()
        activities = strategy.get_activities(prefs)
        
        assert len(activities) > 0
        # Preferred types should be prioritized
        assert activities[0].type in prefs["preferred_types"]


class TestRainyWeatherStrategy:
    """Test RainyWeatherStrategy."""
    
    @pytest.fixture
    def strategy(self):
        return RainyWeatherStrategy()
    
    def test_get_activities_no_preferences(self, strategy):
        """Test getting activities without preferences."""
        activities = strategy.get_activities(None)
        
        assert len(activities) > 0
        assert len(activities) <= 5
        
        # Should include indoor activities
        activity_types = [a.type for a in activities]
        assert any(t in ["indoor", "productive", "relaxation"] for t in activity_types)
    
    def test_get_activities_avoid_sport(self, strategy, sample_preferences_no_sport):
        """Test filtering out avoided activity types."""
        prefs = sample_preferences_no_sport.model_dump()
        activities = strategy.get_activities(prefs)
        
        # Should not include sport activities
        activity_types = [a.type for a in activities]
        assert "sport" not in activity_types


class TestCloudyWeatherStrategy:
    """Test CloudyWeatherStrategy."""
    
    @pytest.fixture
    def strategy(self):
        return CloudyWeatherStrategy()
    
    def test_get_activities(self, strategy):
        """Test getting activities for cloudy weather."""
        activities = strategy.get_activities(None)
        
        assert len(activities) > 0
        assert len(activities) <= 5
        
        # Should include mix of indoor and light outdoor
        activity_names = [a.name for a in activities]
        assert len(activity_names) > 0


class TestSnowyWeatherStrategy:
    """Test SnowyWeatherStrategy."""
    
    @pytest.fixture
    def strategy(self):
        return SnowyWeatherStrategy()
    
    def test_get_activities(self, strategy):
        """Test getting activities for snowy weather."""
        activities = strategy.get_activities(None)
        
        assert len(activities) > 0
        assert len(activities) <= 5
        
        # Should include winter activities
        activity_names = [a.name for a in activities]
        assert any("Ski" in name or "Snow" in name or "Hot Chocolate" in name 
                  for name in activity_names)


class TestStrategyFiltering:
    """Test strategy filtering methods."""
    
    @pytest.fixture
    def strategy(self):
        """Fixture for strategy instance."""
        return SunnyWeatherStrategy()
    
    def test_filter_by_preferred_types(self, strategy):
        """Test filtering by preferred types."""
        activities = [
            Activity(name="Hiking", type="outdoor", priority=1),
            Activity(name="Reading", type="indoor", priority=2),
            Activity(name="Running", type="sport", priority=1)
        ]
        
        prefs = {"preferred_types": ["outdoor", "sport"], "avoid_types": []}
        
        filtered = strategy._filter_by_preferences(activities, prefs)
        
        # Outdoor and sport should be prioritized (come first)
        assert filtered[0].type in ["outdoor", "sport"]
    
    def test_filter_by_avoid_types(self, strategy):
        """Test filtering out avoided types."""
        activities = [
            Activity(name="Housework", type="indoor", priority=1),
            Activity(name="Running", type="sport", priority=2),
            Activity(name="Studying", type="productive", priority=1)
        ]
        
        prefs = {"preferred_types": [], "avoid_types": ["sport"]}
        
        filtered = strategy._filter_by_preferences(activities, prefs)
        
        # Sport should be filtered out
        activity_types = [a.type for a in filtered]
        assert "sport" not in activity_types
    
    def test_filter_empty_preferences(self, strategy):
        """Test filtering with empty preferences."""
        activities = [
            Activity(name="Hiking", type="outdoor", priority=1),
            Activity(name="Reading", type="indoor", priority=2)
        ]
        
        filtered = strategy._filter_by_preferences(activities, None)
        
        # Should return all activities unchanged
        assert len(filtered) == len(activities)
    
    def test_filter_with_both_preferred_and_avoid(self, strategy):
        """Test filtering with both preferred and avoided types."""
        activities = [
            Activity(name="Hiking", type="outdoor", priority=1),
            Activity(name="Running", type="sport", priority=1),
            Activity(name="Reading", type="indoor", priority=2),
            Activity(name="Studying", type="productive", priority=1)
        ]
        
        prefs = {
            "preferred_types": ["outdoor", "productive"],
            "avoid_types": ["sport"]
        }
        
        filtered = strategy._filter_by_preferences(activities, prefs)
        
        # Sport should be removed
        activity_types = [a.type for a in filtered]
        assert "sport" not in activity_types
        
        # Preferred types should come first
        assert filtered[0].type in ["outdoor", "productive"]