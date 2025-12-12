"""Tests for WeatherStation module."""

import pytest
from unittest.mock import Mock

from app.weather.weather_station import WeatherStation
from app.db.models import Weather


class TestWeatherStation:
    """Test WeatherStation (Observer Subject)."""
    
    def test_weather_station_initialization(self, weather_station):
        """Test WeatherStation initialization."""
        assert weather_station.observers == []
        assert weather_station.current_weather is None
    
    def test_attach_observer(self, weather_station):
        """Test attaching an observer."""
        observer = Mock()
        
        weather_station.attach(observer)
        
        assert observer in weather_station.observers
        assert len(weather_station.observers) == 1
    
    def test_attach_multiple_observers(self, weather_station):
        """Test attaching multiple observers."""
        observer1 = Mock()
        observer2 = Mock()
        
        weather_station.attach(observer1)
        weather_station.attach(observer2)
        
        assert len(weather_station.observers) == 2
    
    def test_detach_observer(self, weather_station):
        """Test detaching an observer."""
        observer = Mock()
        weather_station.attach(observer)
        
        weather_station.detach(observer)
        
        assert observer not in weather_station.observers
        assert len(weather_station.observers) == 0
    
    def test_notify_observers(self, weather_station, sample_weather_clear):
        """Test notifying observers."""
        observer1 = Mock()
        observer2 = Mock()
        
        weather_station.attach(observer1)
        weather_station.attach(observer2)
        
        weather_station.notify(sample_weather_clear, "Lviv")
        
        # Both observers should be called
        observer1.update.assert_called_once_with(sample_weather_clear, "Lviv")
        observer2.update.assert_called_once_with(sample_weather_clear, "Lviv")
    
    def test_check_weather_first_time(self, weather_station, sample_weather_clear):
        """Test checking weather for the first time."""
        observer = Mock()
        weather_station.attach(observer)
        weather_station.weather_api.get_weather.return_value = sample_weather_clear
        
        weather_station.check_weather("Lviv")
        
        # Observer should be notified
        observer.update.assert_called_once_with(sample_weather_clear, "Lviv")
        assert weather_station.current_weather == sample_weather_clear
    
    def test_check_weather_changed(self, weather_station, sample_weather_clear, sample_weather_rain):
        """Test checking weather when it changed."""
        observer = Mock()
        weather_station.attach(observer)
        
        # First check
        weather_station.weather_api.get_weather.return_value = sample_weather_clear
        weather_station.check_weather("Lviv")
        
        # Weather changed
        weather_station.weather_api.get_weather.return_value = sample_weather_rain
        weather_station.check_weather("Lviv")
        
        # Observer should be called twice (once for each change)
        assert observer.update.call_count == 2
    
    def test_check_weather_unchanged(self, weather_station, sample_weather_clear):
        """Test checking weather when it hasn't changed."""
        observer = Mock()
        weather_station.attach(observer)
        weather_station.weather_api.get_weather.return_value = sample_weather_clear
        
        # Check twice with same weather
        weather_station.check_weather("Lviv")
        weather_station.check_weather("Lviv")
        
        # Observer should be called only once
        assert observer.update.call_count == 1
    
    def test_check_weather_temperature_change(self, weather_station, sample_weather_clear):
        """Test that significant temperature change triggers notification."""
        observer = Mock()
        weather_station.attach(observer)
        
        # First check
        weather_station.weather_api.get_weather.return_value = sample_weather_clear
        weather_station.check_weather("Lviv")
        
        # Temperature changed by 6 degrees (> 5 threshold)
        weather_changed = Weather(
            condition="Clear",
            temperature=28.5,  # +6 degrees
            humidity=65,
            wind_speed=3.2
        )
        weather_station.weather_api.get_weather.return_value = weather_changed
        weather_station.check_weather("Lviv")
        
        # Should notify observer
        assert observer.update.call_count == 2
    
    def test_check_weather_force_notify(self, weather_station, sample_weather_clear):
        """Test force notification even if weather unchanged."""
        observer = Mock()
        weather_station.attach(observer)
        weather_station.weather_api.get_weather.return_value = sample_weather_clear
        
        # Check twice with force_notify
        weather_station.check_weather("Lviv", force_notify=False)
        weather_station.check_weather("Lviv", force_notify=True)
        
        # Observer should be called twice
        assert observer.update.call_count == 2