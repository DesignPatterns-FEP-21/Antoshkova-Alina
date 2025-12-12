"""Base activity definitions."""

from typing import List
from app.db.models import Activity


class ActivityLibrary:
    """Library of predefined activities."""
    
    # Outdoor activities
    HIKING = Activity(
        name="Hiking",
        type="outdoor",
        priority=1,
        description="Explore nature trails and mountains",
        duration_minutes=180
    )
    
    CYCLING = Activity(
        name="Cycling",
        type="sport", 
        priority=1,
        description="Bike ride through scenic routes",
        duration_minutes=120
    )
    
    PICNIC = Activity(
        name="Picnic",
        type="social", 
        priority=2,
        description="Outdoor meal with friends or family",
        duration_minutes=90
    )
    
    RUNNING = Activity(
        name="Running",
        type="sport",
        priority=1,
        description="Morning or evening run",
        duration_minutes=45
    )
    
    PARK_WALK = Activity(
        name="Park Walk",
        type="outdoor",
        priority=2,
        description="Relaxing walk in the park",
        duration_minutes=60
    )
    
    # Indoor activities
    HOUSEWORK = Activity(
        name="Housework",
        type="productive", # ВИПРАВЛЕНО: Було 'indoor', але тест очікує 'productive'
        priority=3,
        description="Cleaning and organizing home",
        duration_minutes=120
    )
    
    STUDYING = Activity(
        name="Studying",
        type="productive",
        priority=2,
        description="Learning new subjects",
        duration_minutes=90
    )
    
    READING = Activity(
        name="Reading",
        type="relaxation",
        priority=2,
        description="Read a good book",
        duration_minutes=60
    )
    
    COOKING = Activity(
        name="Cooking",
        type="indoor",
        priority=2,
        description="Prepare delicious meals",
        duration_minutes=90
    )
    
    MOVIE_NIGHT = Activity(
        name="Movie Night",
        type="relaxation",
        priority=3,
        description="Watch films or series",
        duration_minutes=120
    )
    
    YOGA = Activity(
        name="Yoga",
        type="sport",
        priority=2,
        description="Indoor yoga session",
        duration_minutes=60
    )
    
    GAMING = Activity(
        name="Gaming",
        type="relaxation",
        priority=3,
        description="Play video games",
        duration_minutes=90
    )
    
    # Sport activities
    GYM_WORKOUT = Activity(
        name="Gym Workout",
        type="sport",
        priority=1,
        description="Strength and cardio training",
        duration_minutes=90
    )
    
    SWIMMING = Activity(
        name="Swimming",
        type="sport",
        priority=1,
        description="Swimming session",
        duration_minutes=60
    )
    
    # Social activities
    CAFE_VISIT = Activity(
        name="Cafe Visit",
        type="social",
        priority=2,
        description="Meet friends at a cafe",
        duration_minutes=90
    )
    
    SHOPPING = Activity(
        name="Shopping",
        type="indoor", 
        priority=3,
        description="Shopping for necessities",
        duration_minutes=120
    )
    
    MUSEUM_VISIT = Activity(
        name="Museum Visit",
        type="cultural",
        priority=2,
        description="Explore art and history",
        duration_minutes=120
    )
    
    # Winter activities
    SKIING = Activity(
        name="Skiing",
        type="sport",
        priority=1,
        description="Skiing or snowboarding",
        duration_minutes=180
    )
    
    SNOWMAN_BUILDING = Activity(
        name="Snowman Building",
        type="outdoor",
        priority=3,
        description="Fun winter activity",
        duration_minutes=60
    )
    
    HOT_CHOCOLATE = Activity(
        name="Hot Chocolate Time",
        type="relaxation",
        priority=3,
        description="Cozy time with hot drinks",
        duration_minutes=30
    )
    
    @classmethod
    def get_outdoor_activities(cls) -> List[Activity]:
        """Get all activities that are primarily outdoor (type='outdoor')."""
        return [
            cls.HIKING, 
            cls.PARK_WALK, 
            cls.SNOWMAN_BUILDING
        ]
    
    @classmethod
    def get_indoor_activities(cls) -> List[Activity]:
        """Get all activities that are primarily indoor (type='indoor')."""
        return [
            cls.COOKING,
            cls.SHOPPING
        ]
    
    @classmethod
    def get_sport_activities(cls) -> List[Activity]:
        """Get all sport activities (type='sport')."""
        return [
            cls.RUNNING, 
            cls.GYM_WORKOUT, 
            cls.SWIMMING,
            cls.CYCLING,
            cls.YOGA,
            cls.SKIING
        ]
    
    @classmethod
    def get_winter_activities(cls) -> List[Activity]:
        """Get all winter activities."""
        return [
            cls.SKIING, cls.SNOWMAN_BUILDING, cls.HOT_CHOCOLATE
        ]
    
    @classmethod
    def get_social_activities(cls) -> List[Activity]:
        """Get all social activities."""
        return [
            cls.CAFE_VISIT, cls.PICNIC, cls.MUSEUM_VISIT
        ]