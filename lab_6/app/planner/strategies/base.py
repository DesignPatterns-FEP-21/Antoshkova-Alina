"""Base strategy interface."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any
from app.db.models import Activity


class WeatherStrategy(ABC):
    """Abstract base class for weather strategies."""
    
    @abstractmethod
    def get_activities(self, user_preferences: Dict[str, Any] = None) -> List[Activity]:
        """
        Get activities based on weather and user preferences.
        
        Args:
            user_preferences: User preferences dictionary
            
        Returns:
            List of recommended activities
        """
        pass
    
    def _filter_by_preferences(
        self,
        activities: List[Activity],
        preferences: Dict[str, Any]
    ) -> List[Activity]:
        """
        Filter activities based on user preferences.
        
        Args:
            activities: List of activities to filter
            preferences: User preferences
            
        Returns:
            Filtered list of activities
        """
        if not preferences:
            return activities
        
        filtered = []
        
        preferred_types = preferences.get("preferred_types", [])
        avoid_types = preferences.get("avoid_types", [])
        
        for activity in activities:
            # Skip avoided types
            if activity.type in avoid_types:
                continue
            
            # Prioritize preferred types
            if preferred_types and activity.type in preferred_types:
                filtered.insert(0, activity)
            else:
                filtered.append(activity)
        
        return filtered
    
    def _sort_by_priority(self, activities: List[Activity]) -> List[Activity]:
        """Sort activities by priority."""
        return sorted(activities, key=lambda x: x.priority)