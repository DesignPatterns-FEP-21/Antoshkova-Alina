from typing import Dict, Any
import random
import time
from .base import Environment
from ..observer.events import EnvironmentEvent, EventType
from ..observer.event_bus import EventBus


class AirEnvironment(Environment):
    """Air environment simulation"""
    
    def __init__(self, event_bus: EventBus):
        super().__init__(event_bus)
        self.wind_speed = 5.0  
        self.wind_direction = 180.0
        self.visibility = 1000.0  
        self.temperature = 20.0 
        self.pressure = 1013.25  
    
    def sample(self) -> Dict[str, Any]:
        """Sample current air conditions"""
        self.wind_speed = max(0, self._random_fluctuation(self.wind_speed, 2.0))
        self.wind_direction = (self.wind_direction + random.uniform(-10, 10)) % 360
        self.visibility = max(50, self._random_fluctuation(self.visibility, 100))
        self.temperature = self._random_fluctuation(self.temperature, 1.0)
        
        self.current_readings = {
            "wind_speed": round(self.wind_speed, 2),
            "wind_direction": round(self.wind_direction, 2),
            "visibility": round(self.visibility, 2),
            "temperature": round(self.temperature, 2),
            "pressure": round(self.pressure, 2),
            "timestamp": time.time()
        }
        
        # Check for critical conditions and fire events
        if self.wind_speed > 12.0:
            severity = min(1.0, self.wind_speed / 20.0)
            event = EnvironmentEvent(
                event_type=EventType.WIND_CHANGE,
                severity=severity,
                data={"wind_speed": self.wind_speed, "wind_direction": self.wind_direction},
                timestamp=time.time()
            )
            self._publish_event(event)
        
        if self.visibility < 200:
            severity = 1.0 - (self.visibility / 200)
            event = EnvironmentEvent(
                event_type=EventType.VISIBILITY_CHANGE,
                severity=severity,
                data={"visibility": self.visibility},
                timestamp=time.time()
            )
            self._publish_event(event)
        
        return self.current_readings
    
    def set_wind(self, speed: float, direction: float):
        """Manually set wind conditions (for testing)"""
        self.wind_speed = speed
        self.wind_direction = direction