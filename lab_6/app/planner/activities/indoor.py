"""Indoor activity definitions."""

from app.db.models import Activity


class IndoorActivities:
    """Collection of indoor activities."""
    
    BAKING = Activity(
        name="Baking",
        type="indoor",
        priority=2,
        description="Bake delicious treats",
        duration_minutes=120
    )
    
    CRAFTS = Activity(
        name="Arts and Crafts",
        type="indoor",
        priority=3,
        description="Creative DIY projects",
        duration_minutes=90
    )
    
    BOARD_GAMES = Activity(
        name="Board Games",
        type="indoor",
        priority=3,
        description="Fun games with family or friends",
        duration_minutes=120
    )
    
    MEDITATION = Activity(
        name="Meditation",
        type="relaxation",
        priority=2,
        description="Mindfulness and relaxation practice",
        duration_minutes=30
    )
    
    JOURNALING = Activity(
        name="Journaling",
        type="productive",
        priority=2,
        description="Reflective writing and planning",
        duration_minutes=45
    )
    
    ONLINE_COURSE = Activity(
        name="Online Course",
        type="productive",
        priority=2,
        description="Learn new skills online",
        duration_minutes=90
    )
    
    PODCAST_LISTENING = Activity(
        name="Podcast Listening",
        type="relaxation",
        priority=3,
        description="Listen to interesting podcasts",
        duration_minutes=60
    )