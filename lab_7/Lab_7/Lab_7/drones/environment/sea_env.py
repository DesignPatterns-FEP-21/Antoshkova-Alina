from typing import Dict, Any
import random
import time
from .base import Environment
from ..observer.events import EnvironmentEvent, EventType
from ..observer.event_bus import EventBus


class SeaEnvironment(Environment):
    """Sea/underwater environment simulation"""
    
    def __init__(self, event_bus: EventBus):
        super().__init__(event_bus)
        self.wave_height = 1.0
        self.current_speed = 0.5  
        self.current_direction = 90.0
        self.salinity = 35.0 
        self.temperature = 15.0 
        self.visibility = 20.0  
    
    def sample(self) -> Dict[str, Any]:
        """Sample current sea conditions"""
        self.wave_height = max(0, self._random_fluctuation(self.wave_height, 0.5))
        self.current_speed = max(0, self._random_fluctuation(self.current_speed, 0.3))
        self.current_direction = (self.current_direction + random.uniform(-15, 15)) % 360
        self.visibility = max(5, self._random_fluctuation(self.visibility, 3))
        
        self.current_readings = {
            "wave_height": round(self.wave_height, 2),
            "current_speed": round(self.current_speed, 2),
            "current_direction": round(self.current_direction, 2),
            "salinity": round(self.salinity, 2),
            "temperature": round(self.temperature, 2),
            "visibility": round(self.visibility, 2),
            "timestamp": time.time()
        }
        
        # Check for critical conditions
        if self.wave_height > 2.5:
            severity = min(1.0, self.wave_height / 5.0)
            event = EnvironmentEvent(
                event_type=EventType.WAVE_CHANGE,
                severity=severity,
                data={"wave_height": self.wave_height},
                timestamp=time.time()
            )
            self._publish_event(event)
        
        if self.current_speed > 1.0:
            severity = min(1.0, self.current_speed / 2.0)
            event = EnvironmentEvent(
                event_type=EventType.CURRENT_CHANGE,
                severity=severity,
                data={"current_speed": self.current_speed, "current_direction": self.current_direction},
                timestamp=time.time()
            )
            self._publish_event(event)
        
        return self.current_readings
    
    def set_waves(self, height: float):
        """Manually set wave conditions (for testing)"""
        self.wave_height = height