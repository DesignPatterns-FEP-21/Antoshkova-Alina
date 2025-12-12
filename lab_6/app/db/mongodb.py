"""MongoDB connection and operations."""

from typing import Optional, List, Dict, Any
from datetime import datetime
from pymongo import MongoClient, DESCENDING
from pymongo.database import Database
from pymongo.collection import Collection

from app.core import settings, logger


class MongoDB:
    """MongoDB connection manager."""
    
    def __init__(self):
        self.client: Optional[MongoClient] = None
        self.db: Optional[Database] = None
        
    def connect(self):
        """Establish MongoDB connection."""
        try:
            self.client = MongoClient(settings.mongodb_url)
            self.db = self.client[settings.mongodb_db_name]
            
            self.client.server_info()
            logger.info(f"Connected to MongoDB: {settings.mongodb_db_name}")
            
            self._create_indexes()
            
        except Exception as e:
            logger.error(f"Failed to connect to MongoDB: {e}")
            raise
    
    def disconnect(self):
        """Close MongoDB connection."""
        if self.client:
            self.client.close()
            logger.info("Disconnected from MongoDB")
    
    def _create_indexes(self):
        """Create database indexes."""
        try:
            self.db.plans.create_index([("date", DESCENDING)])
            self.db.plans.create_index([("user_id", 1)])
            self.db.preferences.create_index([("user_id", 1)], unique=True)
            self.db.users.create_index([("email", 1)], unique=True)
            self.db.users.create_index([("user_id", 1)], unique=True)
            
            logger.debug("Database indexes created")
            
        except Exception as e:
            logger.warning(f"Failed to create indexes: {e}")
    
    @property
    def plans(self) -> Collection:
        return self.db.plans
    
    @property
    def preferences(self) -> Collection:
        return self.db.preferences
    
    @property
    def weather_history(self) -> Collection:
        return self.db.weather_history
    
    @property
    def users(self) -> Collection:
        return self.db.users
    
    # User operations
    def create_user(self, user_data: Dict[str, Any]) -> str:
        """Create new user."""
        try:
            result = self.users.insert_one(user_data)
            logger.info(f"User created: {user_data['email']}")
            return str(result.inserted_id)
        except Exception as e:
            logger.error(f"Failed to create user: {e}")
            raise
    
    def get_user_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """Get user by email."""
        try:
            return self.users.find_one({"email": email})
        except Exception as e:
            logger.error(f"Failed to get user: {e}")
            return None
    
    def get_user_by_id(self, user_id: str) -> Optional[Dict[str, Any]]:
        """Get user by ID."""
        try:
            return self.users.find_one({"user_id": user_id})
        except Exception as e:
            logger.error(f"Failed to get user: {e}")
            return None
    
    def update_user_city(self, user_id: str, city: str) -> bool:
        """Update user's city."""
        try:
            self.users.update_one(
                {"user_id": user_id},
                {"$set": {"city": city}}
            )
            logger.info(f"User city updated: {user_id} -> {city}")
            return True
        except Exception as e:
            logger.error(f"Failed to update user city: {e}")
            return False
    
    # Plan operations
    def save_plan(self, plan_data: Dict[str, Any]) -> str:
        try:
            result = self.plans.insert_one(plan_data)
            logger.debug(f"Plan saved to MongoDB: {result.inserted_id}")
            return str(result.inserted_id)
        except Exception as e:
            logger.error(f"Failed to save plan: {e}")
            raise
    
    def get_latest_plan(self, user_id: str) -> Optional[Dict[str, Any]]:
        try:
            plan = self.plans.find_one(
                {"user_id": user_id},
                sort=[("date", DESCENDING)]
            )
            return plan
        except Exception as e:
            logger.error(f"Failed to get latest plan: {e}")
            return None
    
    def get_plans_history(self, user_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        try:
            plans = list(self.plans.find(
                {"user_id": user_id},
                sort=[("date", DESCENDING)],
                limit=limit
            ))
            return plans
        except Exception as e:
            logger.error(f"Failed to get plans history: {e}")
            return []
    
    def save_preferences(self, preferences: Dict[str, Any]) -> bool:
        try:
            self.preferences.update_one(
                {"user_id": preferences["user_id"]},
                {"$set": preferences},
                upsert=True
            )
            logger.debug(f"Preferences saved for user: {preferences['user_id']}")
            return True
        except Exception as e:
            logger.error(f"Failed to save preferences: {e}")
            return False
    
    def get_preferences(self, user_id: str) -> Optional[Dict[str, Any]]:
        try:
            prefs = self.preferences.find_one({"user_id": user_id})
            return prefs
        except Exception as e:
            logger.error(f"Failed to get preferences: {e}")
            return None
    
    def save_weather_history(self, weather_data: Dict[str, Any]):
        try:
            weather_data["timestamp"] = datetime.now()
            self.weather_history.insert_one(weather_data)
            logger.debug("Weather data saved to history")
        except Exception as e:
            logger.error(f"Failed to save weather history: {e}")


db = MongoDB()