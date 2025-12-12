"""Cloudy weather strategy."""

from typing import List, Dict, Any
from app.db.models import Activity
from app.planner.activities.base import ActivityLibrary
from .base import WeatherStrategy


class CloudyWeatherStrategy(WeatherStrategy):
    """Strategy for cloudy weather."""
    
    def get_activities(self, user_preferences: Dict[str, Any] = None) -> List[Activity]:
        """Get activities for cloudy weather."""
        activities = [
            ActivityLibrary.PARK_WALK,
            ActivityLibrary.CAFE_VISIT,
            ActivityLibrary.SHOPPING,
            ActivityLibrary.MUSEUM_VISIT,
            ActivityLibrary.STUDYING,
            ActivityLibrary.YOGA,
            ActivityLibrary.COOKING,
        ]
        
        # Filter by preferences
        filtered = self._filter_by_preferences(activities, user_preferences or {})
        
        # Sort by priority
        sorted_activities = self._sort_by_priority(filtered)
        
        # Return top 5
        return sorted_activities[:5]