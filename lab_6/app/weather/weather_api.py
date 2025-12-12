"""OpenWeatherMap API integration."""

import requests
from typing import Optional
from app.db.models import Weather
from app.core import settings, logger


class WeatherAPI:
    """OpenWeatherMap API client."""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or settings.openweather_api_key
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    def get_weather(self, city: str) -> Optional[Weather]:
        """
        Fetch weather data for a city.
        
        Args:
            city: City name
            
        Returns:
            Weather object or None if failed
        """
        try:
            params = {
                "q": city,
                "appid": self.api_key,
                "units": "metric"
            }
            
            logger.debug(f"Fetching weather for {city}")
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            weather = Weather(
                condition=data["weather"][0]["main"],
                temperature=data["main"]["temp"],
                humidity=data["main"].get("humidity"),
                wind_speed=data["wind"].get("speed"),
                description=data["weather"][0].get("description", "")
            )
            
            logger.info(f"Weather fetched: {weather.condition}, {weather.temperature}°C in {city}")
            
            return weather
            
        except requests.RequestException as e:
            logger.error(f"Failed to fetch weather: {e}")
            return None
        except KeyError as e:
            logger.error(f"Invalid weather data format: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error fetching weather: {e}")
            return None