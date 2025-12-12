from typing import Dict, Any

from drones.template.base import DroneMission
from .base import ReactionStrategy


class CrackReaction(ReactionStrategy):
    """Strategy for reacting to surface cracks and obstacles"""
    
    def react(self, mission: 'DroneMission', reading: Dict[str, Any]) -> bool:
        """React to terrain obstacles and cracks"""
        obstacle_detected = reading.get('obstacle_detected', False)
        terrain_roughness = reading.get('terrain_roughness', 0)
        
        if obstacle_detected:
            self._log_reaction("Obstacle detected ahead!")
            
            # Stop and assess
            mission.controller.hold()
            self._log_reaction("Stopping to assess obstacle")
            
            # Route around obstacle
            self._log_reaction("Routing around obstacle")
            mission.controller.adjust_course({'x': 5.0, 'y': 5.0})
            
            return True
        
        if terrain_roughness > mission.config.thresholds.get('max_terrain_roughness', 5.0):
            self._log_reaction(f"High terrain roughness: {terrain_roughness}")
            
            # Slow down and be cautious
            self._log_reaction("Reducing speed for rough terrain")
            mission.controller.hold()
            
            return True
        
        return True