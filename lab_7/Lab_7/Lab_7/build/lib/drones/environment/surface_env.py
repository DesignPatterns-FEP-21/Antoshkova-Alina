from typing import Dict, Any
import random
import time
from .base import Environment
from ..observer.events import EnvironmentEvent, EventType
from ..observer.event_bus import EventBus


class SurfaceEnvironment(Environment):
    """Surface/ground environment simulation"""
    
    def __init__(self, event_bus: EventBus):
        super().__init__(event_bus)
        self.terrain_roughness = 2.0  # 0-10 scale
        self.obstacle_density = 0.2  # 0-1 probability
        self.temperature = 22.0  # celsius
        self.humidity = 60.0  # percentage
        self.cracks_detected = []
    
    def sample(self) -> Dict[str, Any]:
        """Sample current surface conditions"""
        # Add random fluctuations
        self.terrain_roughness = max(0, min(10, self._random_fluctuation(self.terrain_roughness, 0.5)))
        
        # Random obstacle detection
        obstacle_detected = random.random() < self.obstacle_density
        
        # Random crack detection (for inspection missions)
        crack_detected = random.random() < 0.1
        if crack_detected:
            crack_info = {
                "position": (random.uniform(0, 100), random.uniform(0, 100)),
                "severity": random.uniform(0.3, 1.0),
                "length": random.uniform(0.1, 2.0)  # meters
            }
            self.cracks_detected.append(crack_info)
        
        self.current_readings = {
            "terrain_roughness": round(self.terrain_roughness, 2),
            "obstacle_detected": obstacle_detected,
            "temperature": round(self.temperature, 2),
            "humidity": round(self.humidity, 2),
            "cracks_count": len(self.cracks_detected),
            "timestamp": time.time()
        }
        
        # Fire events for obstacles
        if obstacle_detected:
            event = EnvironmentEvent(
                event_type=EventType.OBSTACLE_DETECTED,
                severity=0.6,
                data={"obstacle_position": "ahead"},
                timestamp=time.time()
            )
            self._publish_event(event)
        
        # Fire events for high terrain roughness
        if self.terrain_roughness > 6.0:
            severity = min(1.0, self.terrain_roughness / 10.0)
            event = EnvironmentEvent(
                event_type=EventType.TERRAIN_CHANGE,
                severity=severity,
                data={"terrain_roughness": self.terrain_roughness},
                timestamp=time.time()
            )
            self._publish_event(event)
        
        return self.current_readings
    
    def get_cracks(self):
        """Get all detected cracks"""
        return self.cracks_detected
    
    def clear_cracks(self):
        """Clear crack history"""
        self.cracks_detected = []