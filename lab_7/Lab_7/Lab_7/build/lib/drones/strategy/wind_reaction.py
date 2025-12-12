from typing import Dict, Any

from drones.template.base import DroneMission
from .base import ReactionStrategy
import math


class WindReaction(ReactionStrategy):
    """Strategy for reacting to wind conditions"""
    
    def react(self, mission: 'DroneMission', reading: Dict[str, Any]) -> bool:
        """React to wind changes"""
        wind_speed = reading.get('wind_speed', 0)
        wind_direction = reading.get('wind_direction', 0)
        
        if wind_speed > mission.config.thresholds.get('max_wind_speed', 15.0):
            self._log_reaction(f"High wind detected: {wind_speed} m/s")
            
            altitude_adjustment = min(50.0, wind_speed * 2)
            self._log_reaction(f"Increasing altitude by {altitude_adjustment}m")
            mission.controller.adjust_course({'z': altitude_adjustment})
            
            wind_rad = math.radians(wind_direction)
            compensation_x = -math.cos(wind_rad) * wind_speed * 0.3
            compensation_y = -math.sin(wind_rad) * wind_speed * 0.3
            
            self._log_reaction(f"Compensating for wind direction {wind_direction}°")
            mission.controller.adjust_course({
                'x': compensation_x,
                'y': compensation_y
            })
            
            mission.controller.hold()
            
            return True
        
        return True