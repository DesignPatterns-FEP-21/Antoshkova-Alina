"""Day planner - Context and Observer implementation."""

from datetime import datetime
from typing import Dict, Any, Optional, List
from app.db.models import Activity, Weather, DayPlan
from app.db import db
from app.core import logger
from .strategies import (
    WeatherStrategy,
    SunnyWeatherStrategy,
    RainyWeatherStrategy,
    CloudyWeatherStrategy,
    SnowyWeatherStrategy
)


class DayPlanner:
    """
    Day planner - implements Observer pattern and uses Strategy pattern.
    Observes weather changes and regenerates plans accordingly.
    """
    
    def __init__(self, user_id: str = "default_user"):
        self.user_id = user_id
        self.strategy: Optional[WeatherStrategy] = None
        self.current_plan: Optional[DayPlan] = None
        self.location: str = "Unknown"
        
        # Strategy mapping
        self.strategies = {
            "Clear": SunnyWeatherStrategy(),
            "Rain": RainyWeatherStrategy(),
            "Drizzle": RainyWeatherStrategy(),
            "Clouds": CloudyWeatherStrategy(),
            "Snow": SnowyWeatherStrategy(),
            "Thunderstorm": RainyWeatherStrategy(),
            "Mist": CloudyWeatherStrategy(),
            "Fog": CloudyWeatherStrategy(),
        }
    
    def set_strategy(self, weather_condition: str):
        """
        Set strategy based on weather condition (Strategy Pattern).
        
        Args:
            weather_condition: Weather condition string
        """
        self.strategy = self.strategies.get(
            weather_condition,
            CloudyWeatherStrategy()  # Default strategy
        )
        logger.info(f"Strategy set to: {self.strategy.__class__.__name__}")
    
    def generate_plan(self, weather: Weather, location: str) -> DayPlan:
        """
        Generate day plan based on weather.
        
        Args:
            weather: Weather information
            location: City/location name
            
        Returns:
            Generated day plan
        """
        self.location = location
        
        # Set appropriate strategy
        self.set_strategy(weather.condition)
        
        # Get user preferences
        prefs = db.get_preferences(self.user_id)
        
        # Generate activities using strategy
        if self.strategy:
            activities = self.strategy.get_activities(prefs)
        else:
            activities = []
            logger.warning("No strategy set, empty activities list")
        
        # Create plan
        plan = DayPlan(
            date=datetime.now(),
            location=location,
            weather=weather,
            activities=activities,
            user_id=self.user_id
        )
        
        self.current_plan = plan
        
        # Save to database
        plan_dict = plan.model_dump()
        plan_dict['date'] = plan_dict['date'].isoformat()
        plan_dict['created_at'] = plan_dict['created_at'].isoformat()
        
        db.save_plan(plan_dict)
        
        logger.info(f"Plan generated with {len(activities)} activities for {location}")
        
        return plan
    
    def update(self, weather: Weather, location: str):
        """
        Observer pattern update method.
        Called when weather changes.
        
        Args:
            weather: Updated weather information
            location: City/location name
        """
        logger.info(f"DayPlanner received weather update: {weather.condition}, {weather.temperature}°C")
        
        # Check if weather actually changed
        if self.current_plan:
            old_condition = self.current_plan.weather.condition
            if old_condition != weather.condition:
                logger.info(f"Weather changed from {old_condition} to {weather.condition}")
                
                # Log old activities
                old_activities = [a.name for a in self.current_plan.activities]
                
                # Generate new plan
                new_plan = self.generate_plan(weather, location)
                
                # Log new activities
                new_activities = [a.name for a in new_plan.activities]
                
                logger.info(f"Plan updated: {old_activities} → {new_activities}")
            else:
                logger.debug("Weather condition unchanged, keeping current plan")
        else:
            # First plan generation
            self.generate_plan(weather, location)
    
    def get_current_plan(self) -> Optional[DayPlan]:
        """Get current plan."""
        if not self.current_plan:
            # Try to load from database
            plan_data = db.get_latest_plan(self.user_id)
            if plan_data:
                # Convert string dates back to datetime
                plan_data['date'] = datetime.fromisoformat(plan_data['date'])
                plan_data['created_at'] = datetime.fromisoformat(plan_data['created_at'])
                
                self.current_plan = DayPlan(**plan_data)
        
        return self.current_plan
    
    def get_plans_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get historical plans.
        
        Args:
            limit: Maximum number of plans to return
            
        Returns:
            List of historical plans
        """
        return db.get_plans_history(self.user_id, limit)