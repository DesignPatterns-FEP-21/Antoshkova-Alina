"""Weather station - Observer pattern Subject."""

from typing import List, Optional
from app.db.models import Weather
from app.db import db
from app.core import logger
from .weather_api import WeatherAPI


class WeatherStation:
    """
    Weather station - Subject in Observer pattern.
    Monitors weather and notifies observers when it changes.
    """
    
    def __init__(self, weather_api: WeatherAPI):
        self.weather_api = weather_api
        self.observers: List = []
        self.current_weather: Optional[Weather] = None
        self.current_location: str = ""
    
    def attach(self, observer):
        """
        Attach an observer.
        
        Args:
            observer: Observer object with update() method
        """
        if observer not in self.observers:
            self.observers.append(observer)
            logger.info(f"Observer attached: {observer.__class__.__name__}")
    
    def detach(self, observer):
        """
        Detach an observer.
        
        Args:
            observer: Observer to remove
        """
        if observer in self.observers:
            self.observers.remove(observer)
            logger.info(f"Observer detached: {observer.__class__.__name__}")
    
    def notify(self, weather: Weather, location: str):
        """
        Notify all observers about weather change.
        
        Args:
            weather: Updated weather information
            location: City/location name
        """
        logger.info(f"Notifying {len(self.observers)} observers about weather update")
        
        for observer in self.observers:
            try:
                observer.update(weather, location)
            except Exception as e:
                logger.error(f"Error notifying observer {observer.__class__.__name__}: {e}")
    
    def check_weather(self, city: str, force_notify: bool = False):
        """
        Check weather and notify observers if changed.
        
        Args:
            city: City to check weather for
            force_notify: Force notification even if weather unchanged
        """
        logger.info(f"Checking weather for {city}")
        
        new_weather = self.weather_api.get_weather(city)
        
        if not new_weather:
            logger.warning("Failed to fetch weather data")
            return
        
        # Save to history
        db.save_weather_history({
            "location": city,
            "condition": new_weather.condition,
            "temperature": new_weather.temperature,
            "humidity": new_weather.humidity,
            "wind_speed": new_weather.wind_speed,
            "description": new_weather.description
        })
        
        # Check if weather changed
        weather_changed = (
            self.current_weather is None or
            self.current_weather.condition != new_weather.condition or
            abs(self.current_weather.temperature - new_weather.temperature) > 5 or
            self.current_location != city
        )
        
        if weather_changed or force_notify:
            if weather_changed:
                logger.info(f"Weather changed: {self.current_weather.condition if self.current_weather else 'None'} → {new_weather.condition}")
            
            self.current_weather = new_weather
            self.current_location = city
            
            # Notify observers
            self.notify(new_weather, city)
        else:
            logger.debug("Weather unchanged, no notification sent")
    
    def get_current_weather(self) -> Optional[Weather]:
        """Get current weather."""
        return self.current_weather