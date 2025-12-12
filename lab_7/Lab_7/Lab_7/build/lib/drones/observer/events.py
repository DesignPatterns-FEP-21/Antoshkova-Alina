from dataclasses import dataclass
from typing import Any, Dict
from enum import Enum


class EventType(Enum):
    """Types of environment events"""
    WIND_CHANGE = "wind_change"
    WAVE_CHANGE = "wave_change"
    VISIBILITY_CHANGE = "visibility_change"
    OBSTACLE_DETECTED = "obstacle_detected"
    TERRAIN_CHANGE = "terrain_change"
    TEMPERATURE_CHANGE = "temperature_change"
    CURRENT_CHANGE = "current_change"
    EMERGENCY = "emergency"


@dataclass
class EnvironmentEvent:
    """Event fired by environment"""
    event_type: EventType
    severity: float 
    data: Dict[str, Any]
    timestamp: float
    
    def is_critical(self) -> bool:
        """Check if event is critical"""
        return self.severity >= 0.8