"""Data models and schemas."""

from datetime import datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, EmailStr


class Activity(BaseModel):
    """Activity model."""
    name: str
    type: str
    priority: int = Field(ge=1, le=5)
    description: Optional[str] = None
    duration_minutes: Optional[int] = None


class Weather(BaseModel):
    """Weather information model."""
    condition: str
    temperature: float
    humidity: Optional[int] = None
    wind_speed: Optional[float] = None
    description: Optional[str] = None


class UserPreferences(BaseModel):
    """User preferences model."""
    user_id: str
    preferred_types: List[str] = []
    avoid_types: List[str] = []
    working_hours: Dict[str, int] = {"start": 9, "end": 17}
    weekend_mode: bool = True
    intensity_level: str = "moderate"


class User(BaseModel):
    """User model."""
    user_id: str
    email: EmailStr
    name: str
    city: str
    created_at: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "user_123",
                "email": "user@example.com",
                "name": "John Doe",
                "city": "Lviv"
            }
        }


class UserRegistration(BaseModel):
    """User registration request."""
    email: EmailStr
    name: str
    city: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "name": "John Doe",
                "city": "Lviv"
            }
        }


class UserLogin(BaseModel):
    """User login request."""
    email: EmailStr
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com"
            }
        }


class DayPlan(BaseModel):
    """Day plan model."""
    date: datetime
    location: str
    weather: Weather
    activities: List[Activity]
    user_id: str
    created_at: datetime = Field(default_factory=datetime.now)


class WeatherUpdate(BaseModel):
    """Weather update request model."""
    city: Optional[str] = None
    force_update: bool = False