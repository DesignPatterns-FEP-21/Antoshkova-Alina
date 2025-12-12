from typing import Dict
from .base import MovementImplementor
from ..config.mission_config import Coord
import math


class SeaPlatform(MovementImplementor):
    """Sea/underwater drone platform implementation"""
    
    def __init__(self):
        super().__init__()
        self.depth = 0.0
        self.max_depth = 200.0
        self.speed = 5.0  
        self.drone_type = "SeaExplorationDrone"
    
    def takeoff(self) -> bool:
        """Submerge to operational depth"""
        print(f"[SEA PLATFORM] Submerging...")
        self.current_position.z = -10.0
        self.depth = 10.0
        self.is_active = True
        print(f"[SEA PLATFORM] Reached depth: {self.depth}m")
        return True
    
    def land(self) -> bool:
        """Surface the drone"""
        print(f"[SEA PLATFORM] Surfacing from depth {self.depth}m...")
        self.depth = 0.0
        self.current_position.z = 0.0
        self.is_active = False
        print(f"[SEA PLATFORM] Surfaced successfully")
        return True
    
    def move_to(self, coord: Coord) -> bool:
        """Navigate to coordinate underwater"""
        distance = self._calculate_distance(self.current_position, coord)
        time_needed = distance / self.speed
        
        print(f"[SEA PLATFORM] Navigating from {self.current_position} to {coord}")
        print(f"[SEA PLATFORM] Distance: {distance:.2f}m, Time: {time_needed:.2f}s")
        
        self.current_position = Coord(coord.x, coord.y, coord.z)
        self.depth = abs(coord.z)
        
        print(f"[SEA PLATFORM] Arrived at {self.current_position}")
        return True
    
    def adjust_course(self, vector: Dict[str, float]) -> bool:
        """Adjust navigation course"""
        print(f"[SEA PLATFORM] Adjusting course by vector: {vector}")
        
        self.current_position.x += vector.get('x', 0)
        self.current_position.y += vector.get('y', 0)
        
        if 'z' in vector:
            new_depth = self.depth - vector['z'] 
            if 0 <= new_depth <= self.max_depth:
                self.depth = new_depth
                self.current_position.z = -new_depth
                print(f"[SEA PLATFORM] Depth adjusted to {self.depth}m")
        
        return True
    
    def hold_position(self) -> bool:
        """Maintain position against currents"""
        print(f"[SEA PLATFORM] Holding position at {self.current_position}")
        return True
    
    def _calculate_distance(self, pos1: Coord, pos2: Coord) -> float:
        """Calculate 3D distance"""
        return math.sqrt(
            (pos2.x - pos1.x)**2 + 
            (pos2.y - pos1.y)**2 + 
            (pos2.z - pos1.z)**2
        )