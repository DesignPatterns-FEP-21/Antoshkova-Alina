from typing import Dict, Any

from drones.template.base import DroneMission
from .base import ReactionStrategy


class WaveReaction(ReactionStrategy):
    """Strategy for reacting to wave conditions"""
    
    def react(self, mission: 'DroneMission', reading: Dict[str, Any]) -> bool:
        """React to wave changes"""
        wave_height = reading.get('wave_height', 0)
        current_speed = reading.get('current_speed', 0)
        current_direction = reading.get('current_direction', 0)
        
        if wave_height > mission.config.thresholds.get('max_wave_height', 3.0):
            self._log_reaction(f"High waves detected: {wave_height}m")
            
            depth_adjustment = min(30.0, wave_height * 5)
            self._log_reaction(f"Increasing depth by {depth_adjustment}m")
            mission.controller.adjust_course({'z': -depth_adjustment})
            
            return True
        
        if current_speed > 1.0:
            self._log_reaction(f"Strong current detected: {current_speed} m/s at {current_direction}°")
            
            import math
            current_rad = math.radians(current_direction)
            compensation_x = -math.cos(current_rad) * current_speed * 0.5
            compensation_y = -math.sin(current_rad) * current_speed * 0.5
            
            self._log_reaction(f"Compensating for current")
            mission.controller.adjust_course({
                'x': compensation_x,
                'y': compensation_y
            })
            
            return True
        
        return True