"""Snowy weather strategy."""

from typing import List, Dict, Any
from app.db.models import Activity
from app.planner.activities.base import ActivityLibrary
from .base import WeatherStrategy


class SnowyWeatherStrategy(WeatherStrategy):
    """Strategy for snowy weather."""
    
    def get_activities(self, user_preferences: Dict[str, Any] = None) -> List[Activity]:
        """Get activities for snowy weather."""
        activities = [
            ActivityLibrary.SKIING,
            ActivityLibrary.SNOWMAN_BUILDING,
            ActivityLibrary.HOT_CHOCOLATE,
            ActivityLibrary.READING,
            ActivityLibrary.MOVIE_NIGHT,
            ActivityLibrary.COOKING,
            ActivityLibrary.GAMING,
        ]
        
        # Filter by preferences
        filtered = self._filter_by_preferences(activities, user_preferences or {})
        
        # Sort by priority
        sorted_activities = self._sort_by_priority(filtered)
        
        # Return top 5
        return sorted_activities[:5]