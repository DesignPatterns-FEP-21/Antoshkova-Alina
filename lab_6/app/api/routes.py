"""API routes."""

from typing import Optional
from fastapi import APIRouter, HTTPException, Query, Cookie, Response
from datetime import datetime
import uuid

from app.db.models import (
    UserPreferences, 
    WeatherUpdate, 
    UserRegistration, 
    UserLogin,
    User
)
from app.db import db
from app.core import logger
from app.tasks import task_scheduler


router = APIRouter()

# Global references
weather_station = None
user_planners = {}  # Dictionary to store planner for each user


def set_components(ws):
    """Set global components."""
    global weather_station
    weather_station = ws


def get_or_create_planner(user_id: str, city: str):
    """Get or create planner for user."""
    from app.planner import DayPlanner
    
    if user_id not in user_planners:
        planner = DayPlanner(user_id=user_id)
        user_planners[user_id] = planner
        
        # Attach planner to weather station
        if weather_station:
            if planner not in weather_station.observers:
                weather_station.attach(planner)
                logger.info(f"Planner attached for user: {user_id}")
    
    return user_planners[user_id]


@router.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "🌿 Smart Day Planner API",
        "version": "1.0.0",
        "status": "running"
    }


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "database": "connected" if db.client else "disconnected"
    }


# ============================================================================
# User Authentication Endpoints
# ============================================================================

@router.post("/auth/register")
async def register_user(user_data: UserRegistration, response: Response):
    """Register new user."""
    try:
        # Check if user exists
        existing_user = db.get_user_by_email(user_data.email)
        if existing_user:
            raise HTTPException(status_code=400, detail="User already exists")
        
        # Create user
        user_id = str(uuid.uuid4())
        user = User(
            user_id=user_id,
            email=user_data.email,
            name=user_data.name,
            city=user_data.city
        )
        
        db.create_user(user.model_dump())
        
        # Set cookie
        response.set_cookie(
            key="user_id",
            value=user_id,
            httponly=True,
            max_age=30*24*60*60,  # 30 days
            samesite="lax"
        )
        
        # Create planner for user
        get_or_create_planner(user_id, user_data.city)
        
        # Generate initial plan
        if weather_station:
            weather_station.check_weather(user_data.city, force_notify=True)
        
        logger.info(f"User registered: {user_data.email}")
        
        return {
            "message": "User registered successfully",
            "user": {
                "user_id": user_id,
                "email": user.email,
                "name": user.name,
                "city": user.city
            }
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Registration error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/auth/login")
async def login_user(login_data: UserLogin, response: Response):
    """Login user."""
    try:
        user = db.get_user_by_email(login_data.email)
        
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Set cookie
        response.set_cookie(
            key="user_id",
            value=user["user_id"],
            httponly=True,
            max_age=30*24*60*60,
            samesite="lax"
        )
        
        # Create planner for user
        get_or_create_planner(user["user_id"], user["city"])
        
        logger.info(f"User logged in: {login_data.email}")
        
        return {
            "message": "Login successful",
            "user": {
                "user_id": user["user_id"],
                "email": user["email"],
                "name": user["name"],
                "city": user["city"]
            }
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Login error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/auth/logout")
async def logout_user(response: Response):
    """Logout user."""
    response.delete_cookie(key="user_id")
    return {"message": "Logged out successfully"}


@router.get("/auth/me")
async def get_current_user(user_id: Optional[str] = Cookie(None)):
    """Get current user info."""
    if not user_id:
        return {"user": None}
    
    user = db.get_user_by_id(user_id)
    if not user:
        return {"user": None}
    
    return {
        "user": {
            "user_id": user["user_id"],
            "email": user["email"],
            "name": user["name"],
            "city": user["city"]
        }
    }


# ============================================================================
# Plan Endpoints
# ============================================================================

@router.get("/plan/current")
async def get_current_plan(user_id: Optional[str] = Cookie(None)):
    """Get current day plan."""
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        plan_data = db.get_latest_plan(user_id)
        
        if not plan_data:
            user = db.get_user_by_id(user_id)
            if user:
                # Generate initial plan
                planner = get_or_create_planner(user_id, user["city"])
                if weather_station:
                    weather_station.check_weather(user["city"], force_notify=True)
                
                # Try getting plan again
                plan_data = db.get_latest_plan(user_id)
        
        if not plan_data:
            return {"plan": None}
        
        if '_id' in plan_data:
            plan_data['_id'] = str(plan_data['_id'])
        
        return {"plan": plan_data}
        
    except Exception as e:
        logger.error(f"Error retrieving plan: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/plan/history")
async def get_plans_history(
    user_id: Optional[str] = Cookie(None),
    limit: int = Query(default=10, ge=1, le=50)
):
    """Get plans history."""
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        plans = db.get_plans_history(user_id, limit)
        
        for plan in plans:
            if '_id' in plan:
                plan['_id'] = str(plan['_id'])
        
        return {"plans": plans, "count": len(plans)}
        
    except Exception as e:
        logger.error(f"Error retrieving plans history: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# Weather Endpoints
# ============================================================================

@router.post("/weather/update")
async def update_weather(user_id: Optional[str] = Cookie(None)):
    """Force weather update."""
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        user = db.get_user_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        city = user["city"]
        
        logger.info(f"Manual weather update for {city} by user {user_id}")
        
        if weather_station:
            planner = get_or_create_planner(user_id, city)
            weather_station.check_weather(city, force_notify=True)
            
            return {
                "message": f"Weather updated for {city}",
                "city": city,
                "timestamp": datetime.now().isoformat()
            }
        else:
            raise HTTPException(status_code=500, detail="Weather station not available")
            
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating weather: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/weather/current")
async def get_current_weather(user_id: Optional[str] = Cookie(None)):
    """Get current weather."""
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        if weather_station and weather_station.current_weather:
            return {
                "weather": weather_station.current_weather.model_dump(),
                "location": weather_station.current_location,
                "timestamp": datetime.now().isoformat()
            }
        else:
            return {"weather": None}
            
    except Exception as e:
        logger.error(f"Error retrieving weather: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# City Management
# ============================================================================

@router.post("/city/update")
async def update_city(city: str, user_id: Optional[str] = Cookie(None)):
    """Update user's city."""
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        # Update user city in database
        success = db.update_user_city(user_id, city)
        if not success:
            raise HTTPException(status_code=500, detail="Failed to update city")
        
        # Get or create planner for new city
        planner = get_or_create_planner(user_id, city)
        
        # Trigger weather check for new city
        if weather_station:
            weather_station.check_weather(city, force_notify=True)
        
        logger.info(f"City updated to {city} for user {user_id}")
        
        return {
            "message": f"City updated to {city}",
            "city": city
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating city: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# Preferences Endpoints
# ============================================================================

@router.get("/preferences")
async def get_preferences(user_id: Optional[str] = Cookie(None)):
    """Get user preferences."""
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        prefs = db.get_preferences(user_id)
        
        if not prefs:
            return {"preferences": None}
        
        if '_id' in prefs:
            prefs['_id'] = str(prefs['_id'])
        
        return {"preferences": prefs}
        
    except Exception as e:
        logger.error(f"Error retrieving preferences: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/preferences")
async def update_preferences(
    preferences: UserPreferences,
    user_id: Optional[str] = Cookie(None)
):
    """Update user preferences."""
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        # Override user_id from cookie
        preferences.user_id = user_id
        
        prefs_dict = preferences.model_dump()
        success = db.save_preferences(prefs_dict)
        
        if success:
            # Regenerate plan with new preferences
            user = db.get_user_by_id(user_id)
            if user and weather_station:
                planner = get_or_create_planner(user_id, user["city"])
                weather_station.check_weather(user["city"], force_notify=True)
            
            return {
                "message": "Preferences updated successfully",
                "user_id": user_id
            }
        else:
            raise HTTPException(status_code=500, detail="Failed to save preferences")
            
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating preferences: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# Statistics
# ============================================================================

@router.get("/stats")
async def get_stats(user_id: Optional[str] = Cookie(None)):
    """Get usage statistics."""
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        plans = db.get_plans_history(user_id, limit=100)
        
        if not plans:
            return {"stats": None}
        
        weather_conditions = {}
        activity_types = {}
        
        for plan in plans:
            condition = plan.get('weather', {}).get('condition', 'Unknown')
            weather_conditions[condition] = weather_conditions.get(condition, 0) + 1
            
            for activity in plan.get('activities', []):
                act_type = activity.get('type', 'Unknown')
                activity_types[act_type] = activity_types.get(act_type, 0) + 1
        
        return {
            "user_id": user_id,
            "total_plans": len(plans),
            "weather_conditions": weather_conditions,
            "activity_types": activity_types
        }
        
    except Exception as e:
        logger.error(f"Error calculating stats: {e}")
        raise HTTPException(status_code=500, detail=str(e))