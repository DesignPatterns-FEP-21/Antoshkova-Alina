"""Tests for task scheduler."""

import pytest
from unittest.mock import Mock, patch
from datetime import datetime

from app.tasks.scheduler import TaskScheduler


class TestTaskScheduler:
    """Test TaskScheduler."""
    
    @pytest.fixture
    def scheduler(self):
        """TaskScheduler instance."""
        return TaskScheduler()
    
    def test_scheduler_initialization(self, scheduler):
        """Test scheduler initialization."""
        assert scheduler.weather_station is None
        assert scheduler.city == "Lviv"
        assert scheduler.scheduler is not None
    
    def test_set_weather_station(self, scheduler, weather_station):
        """Test setting weather station."""
        scheduler.set_weather_station(weather_station)
        
        assert scheduler.weather_station == weather_station
    
    def test_start_scheduler(self, scheduler, weather_station):
        """Test starting scheduler."""
        scheduler.set_weather_station(weather_station)
        
        scheduler.start()
        
        assert scheduler.scheduler.running
        
        # Cleanup
        scheduler.stop()
    
    def test_stop_scheduler(self, scheduler):
        """Test stopping scheduler."""
        scheduler.start()
        scheduler.stop()
        
        assert not scheduler.scheduler.running
    
    def test_check_weather_job(self, scheduler, weather_station):
        """Test weather check job execution."""
        scheduler.set_weather_station(weather_station)
        weather_station.check_weather = Mock()
        
        scheduler._check_weather_job()
        
        weather_station.check_weather.assert_called_once_with("Lviv")
    
    def test_update_city(self, scheduler):
        """Test updating city for weather checks."""
        scheduler.update_city("Kyiv")
        
        assert scheduler.city == "Kyiv"
    
    def test_trigger_immediate_check(self, scheduler, weather_station):
        """Test triggering immediate weather check."""
        scheduler.set_weather_station(weather_station)
        weather_station.check_weather = Mock()
        
        scheduler.trigger_immediate_check()
        
        weather_station.check_weather.assert_called_once()