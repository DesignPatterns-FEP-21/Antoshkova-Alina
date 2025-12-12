"""Outdoor activity definitions."""

from app.db.models import Activity


class OutdoorActivities:
    """Collection of outdoor activities."""
    
    MOUNTAIN_HIKING = Activity(
        name="Mountain Hiking",
        type="outdoor",
        priority=1,
        description="Challenging mountain trail adventure",
        duration_minutes=240
    )
    
    BEACH_VISIT = Activity(
        name="Beach Visit",
        type="outdoor",
        priority=2,
        description="Relaxing day at the beach",
        duration_minutes=180
    )
    
    FOREST_WALK = Activity(
        name="Forest Walk",
        type="outdoor",
        priority=2,
        description="Peaceful walk through the forest",
        duration_minutes=90
    )
    
    PHOTOGRAPHY = Activity(
        name="Nature Photography",
        type="outdoor",
        priority=3,
        description="Capture beautiful outdoor moments",
        duration_minutes=120
    )
    
    BIRD_WATCHING = Activity(
        name="Bird Watching",
        type="outdoor",
        priority=3,
        description="Observe local bird species",
        duration_minutes=90
    )