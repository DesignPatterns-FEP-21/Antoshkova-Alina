from typing import Dict
from .base import MovementImplementor
from ..config.mission_config import Coord
import math


class SurfacePlatform(MovementImplementor):
    """Surface/ground drone platform implementation"""
    
    def __init__(self):
        super().__init__()
        self.speed = 8.0  
        self.terrain_clearance = 0.5  
        self.drone_type = "AgricultureSurfaceDrone"
    
    def takeoff(self) -> bool:
        """Start ground movement system"""
        print(f"[SURFACE PLATFORM] Starting movement system...")
        self.current_position.z = self.terrain_clearance
        self.is_active = True
        print(f"[SURFACE PLATFORM] System active, clearance: {self.terrain_clearance}m")
        return True
    
    def land(self) -> bool:
        """Stop ground movement system"""
        print(f"[SURFACE PLATFORM] Stopping movement system...")
        self.is_active = False
        print(f"[SURFACE PLATFORM] System stopped")
        return True
    
    def move_to(self, coord: Coord) -> bool:
        """Drive to coordinate"""
        distance = self._calculate_distance_2d(self.current_position, coord)
        time_needed = distance / self.speed
        
        print(f"[SURFACE PLATFORM] Driving from {self.current_position} to {coord}")
        print(f"[SURFACE PLATFORM] Distance: {distance:.2f}m, Time: {time_needed:.2f}s")
        
        self.current_position = Coord(coord.x, coord.y, self.terrain_clearance)
        
        print(f"[SURFACE PLATFORM] Arrived at {self.current_position}")
        return True
    
    def adjust_course(self, vector: Dict[str, float]) -> bool:
        """Adjust driving course"""
        print(f"[SURFACE PLATFORM] Adjusting course by vector: {vector}")
        
        self.current_position.x += vector.get('x', 0)
        self.current_position.y += vector.get('y', 0)
        
        return True
    
    def hold_position(self) -> bool:
        """Stop and hold position"""
        print(f"[SURFACE PLATFORM] Holding position at {self.current_position}")
        return True
    
    def _calculate_distance_2d(self, pos1: Coord, pos2: Coord) -> float:
        """Calculate 2D distance (ground distance)"""
        return math.sqrt(
            (pos2.x - pos1.x)**2 + 
            (pos2.y - pos1.y)**2
        )