"""Rainy weather strategy."""

from typing import List, Dict, Any
from app.db.models import Activity
from app.planner.activities.base import ActivityLibrary
from .base import WeatherStrategy


class RainyWeatherStrategy(WeatherStrategy):
    """Strategy for rainy weather."""
    
    def get_activities(self, user_preferences: Dict[str, Any] = None) -> List[Activity]:
        """Get activities for rainy weather."""
        activities = [
            ActivityLibrary.HOUSEWORK,
            ActivityLibrary.STUDYING,
            ActivityLibrary.READING,
            ActivityLibrary.COOKING,
            ActivityLibrary.MOVIE_NIGHT,
            ActivityLibrary.YOGA,
            ActivityLibrary.GAMING,
            ActivityLibrary.MUSEUM_VISIT,
        ]
        
        # Filter by preferences
        filtered = self._filter_by_preferences(activities, user_preferences or {})
        
        # Sort by priority
        sorted_activities = self._sort_by_priority(filtered)
        
        # Return top 5
        return sorted_activities[:5]