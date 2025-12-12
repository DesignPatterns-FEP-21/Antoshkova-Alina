"""Tests for API routes."""

import pytest
from httpx import AsyncClient
from unittest.mock import Mock, patch, MagicMock
from fastapi import FastAPI

from app.main import app
from app.api import routes


@pytest.fixture
def client():
    """Test client."""
    return AsyncClient(app=app, base_url="http://test")


@pytest.mark.asyncio
class TestAPIRoutes:
    """Test API endpoints."""
    
    async def test_root_endpoint(self, client):
        """Test root endpoint."""
        async with client:
            response = await client.get("/api/")
        
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "Smart Day Planner" in data["message"]
    
    async def test_health_check(self, client):
        """Test health check endpoint."""
        async with client:
            response = await client.get("/api/health")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "timestamp" in data
    
    @patch('app.api.routes.db')
    async def test_get_current_plan(self, mock_db, client):
        """Test getting current plan."""
        mock_db.get_latest_plan.return_value = {
            "_id": "mock_id",
            "date": "2025-11-22T10:00:00",
            "location": "Lviv",
            "weather": {"condition": "Clear", "temperature": 20.0},
            "activities": [{"name": "Hiking", "type": "outdoor", "priority": 1}],
            "user_id": "test_user"
        }
        
        async with client:
            response = await client.get("/api/plan/current?user_id=test_user")
        
        assert response.status_code == 200
        data = response.json()
        assert "plan" in data
        assert data["plan"]["location"] == "Lviv"
    
    @patch('app.api.routes.db')
    async def test_get_current_plan_not_found(self, mock_db, client):
        """Test getting plan when none exists."""
        mock_db.get_latest_plan.return_value = None
        
        async with client:
            response = await client.get("/api/plan/current?user_id=test_user")
        
        assert response.status_code == 200
        data = response.json()
        assert data["plan"] is None
    
    @patch('app.api.routes.weather_station')
    async def test_update_weather(self, mock_ws, client):
        """Test forcing weather update."""
        mock_ws.check_weather = Mock()
        
        async with client:
            response = await client.post(
                "/api/weather/update",
                json={"city": "Lviv", "force_update": True}
            )
        
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        mock_ws.check_weather.assert_called_once()
    
    @patch('app.api.routes.weather_station')
    async def test_get_current_weather(self, mock_ws, client, sample_weather_clear):
        """Test getting current weather."""
        mock_ws.current_weather = sample_weather_clear
        mock_ws.current_location = "Lviv"
        
        async with client:
            response = await client.get("/api/weather/current")
        
        assert response.status_code == 200
        data = response.json()
        assert "weather" in data
        assert data["weather"]["condition"] == "Clear"
    
    @patch('app.api.routes.db')
    async def test_get_preferences(self, mock_db, client, sample_preferences_default):
        """Test getting user preferences."""
        mock_db.get_preferences.return_value = sample_preferences_default.model_dump()
        
        async with client:
            response = await client.get("/api/preferences/test_user")
        
        assert response.status_code == 200
        data = response.json()
        assert "preferences" in data
        assert "outdoor" in data["preferences"]["preferred_types"]
    
    @patch('app.api.routes.db')
    @patch('app.api.routes.weather_station')
    async def test_update_preferences(self, mock_ws, mock_db, client, sample_preferences_default):
        """Test updating user preferences."""
        mock_db.save_preferences.return_value = True
        mock_ws.check_weather = Mock()
        mock_ws.current_weather = Mock()
        
        prefs_data = sample_preferences_default.model_dump()
        
        async with client:
            response = await client.post("/api/preferences", json=prefs_data)
        
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        mock_db.save_preferences.assert_called_once()
    
    @patch('app.api.routes.task_scheduler')
    @patch('app.api.routes.weather_station')
    async def test_update_city(self, mock_ws, mock_scheduler, client):
        """Test updating city."""
        mock_ws.check_weather = Mock()
        mock_scheduler.update_city = Mock()
        
        async with client:
            response = await client.post("/api/city/update?city=Kyiv")
        
        assert response.status_code == 200
        data = response.json()
        assert data["city"] == "Kyiv"
        mock_scheduler.update_city.assert_called_once_with("Kyiv")
    
    @patch('app.api.routes.db')
    async def test_get_plans_history(self, mock_db, client):
        """Test getting plans history."""
        mock_db.get_plans_history.return_value = [
            {"_id": "1", "date": "2025-11-22", "location": "Lviv"},
            {"_id": "2", "date": "2025-11-21", "location": "Kyiv"}
        ]
        
        async with client:
            response = await client.get("/api/plan/history?user_id=test_user&limit=10")
        
        assert response.status_code == 200
        data = response.json()
        assert "plans" in data
        assert len(data["plans"]) == 2
    
    @patch('app.api.routes.db')
    async def test_get_stats(self, mock_db, client):
        """Test getting statistics."""
        mock_db.get_plans_history.return_value = [
            {
                "weather": {"condition": "Clear"},
                "activities": [
                    {"type": "outdoor"},
                    {"type": "sport"}
                ]
            },
            {
                "weather": {"condition": "Rain"},
                "activities": [
                    {"type": "indoor"}
                ]
            }
        ]
        
        async with client:
            response = await client.get("/api/stats?user_id=test_user")
        
        assert response.status_code == 200
        data = response.json()
        assert "total_plans" in data
        assert "weather_conditions" in data
        assert "activity_types" in data