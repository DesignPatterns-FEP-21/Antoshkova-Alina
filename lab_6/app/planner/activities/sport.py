"""Sport activity definitions."""

from app.db.models import Activity


class SportActivities:
    """Collection of sport activities."""
    
    TENNIS = Activity(
        name="Tennis",
        type="sport",
        priority=1,
        description="Play tennis match",
        duration_minutes=90
    )
    
    BASKETBALL = Activity(
        name="Basketball",
        type="sport",
        priority=1,
        description="Basketball game or practice",
        duration_minutes=90
    )
    
    VOLLEYBALL = Activity(
        name="Volleyball",
        type="sport",
        priority=2,
        description="Beach or indoor volleyball",
        duration_minutes=90
    )
    
    BOXING = Activity(
        name="Boxing Training",
        type="sport",
        priority=1,
        description="Boxing workout session",
        duration_minutes=60
    )
    
    STRETCHING = Activity(
        name="Stretching",
        type="sport",
        priority=3,
        description="Flexibility and mobility work",
        duration_minutes=30
    )
    
    PILATES = Activity(
        name="Pilates",
        type="sport",
        priority=2,
        description="Core strengthening exercises",
        duration_minutes=60
    )
    
    DANCE = Activity(
        name="Dancing",
        type="sport",
        priority=2,
        description="Dance class or free dancing",
        duration_minutes=60
    )