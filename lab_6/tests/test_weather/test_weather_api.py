"""Tests for WeatherAPI module."""

import pytest
from unittest.mock import Mock, patch
import requests

from app.weather.weather_api import WeatherAPI
from app.db.models import Weather


class TestWeatherAPI:
    """Test WeatherAPI class."""
    
    @pytest.fixture
    def weather_api(self):
        """WeatherAPI instance with test API key."""
        return WeatherAPI(api_key="test_api_key")
    
    def test_weather_api_initialization(self, weather_api):
        """Test WeatherAPI initialization."""
        assert weather_api.api_key == "test_api_key"
        assert weather_api.base_url == "https://api.openweathermap.org/data/2.5/weather"
    
    @patch('app.weather.weather_api.requests.get')
    def test_get_weather_success(self, mock_get, weather_api, mock_weather_api_response):
        """Test successful weather fetch."""
        # Mock response
        mock_response = Mock()
        mock_response.json.return_value = mock_weather_api_response
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        # Get weather
        weather = weather_api.get_weather("Lviv")
        
        # Assertions
        assert isinstance(weather, Weather)
        assert weather.condition == "Clear"
        assert weather.temperature == 22.5
        assert weather.humidity == 65
        assert weather.wind_speed == 3.2
        
        # Verify API was called correctly
        mock_get.assert_called_once()
        call_args = mock_get.call_args
        assert call_args[0][0] == weather_api.base_url
        assert call_args[1]["params"]["q"] == "Lviv"
        assert call_args[1]["params"]["appid"] == "test_api_key"
    
    @patch('app.weather.weather_api.requests.get')
    def test_get_weather_api_error(self, mock_get, weather_api):
        """Test weather fetch with API error."""
        # Mock error response
        mock_get.side_effect = requests.RequestException("API Error")
        
        # Get weather
        weather = weather_api.get_weather("Lviv")
        
        # Should return None on error
        assert weather is None
    
    @patch('app.weather.weather_api.requests.get')
    def test_get_weather_invalid_response(self, mock_get, weather_api):
        """Test weather fetch with invalid response format."""
        # Mock invalid response
        mock_response = Mock()
        mock_response.json.return_value = {"invalid": "data"}
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        # Get weather
        weather = weather_api.get_weather("Lviv")
        
        # Should return None on invalid data
        assert weather is None
    
    @patch('app.weather.weather_api.requests.get')
    def test_get_weather_timeout(self, mock_get, weather_api):
        """Test weather fetch with timeout."""
        mock_get.side_effect = requests.Timeout("Timeout")
        
        weather = weather_api.get_weather("Lviv")
        
        assert weather is None