from typing import Dict
from .base import MovementImplementor
from ..config.mission_config import Coord
import math


class AirPlatform(MovementImplementor):
    """Air drone platform implementation"""
    
    def __init__(self):
        super().__init__()
        self.altitude = 0.0
        self.max_altitude = 500.0
        self.speed = 15.0  
        self.drone_type = "CriminalSearchAirDrone"
    
    def takeoff(self) -> bool:
        """Takeoff to initial altitude"""
        print(f"[AIR PLATFORM] Taking off...")
        self.current_position.z = 50.0  
        self.altitude = 50.0
        self.is_active = True
        print(f"[AIR PLATFORM] Reached altitude: {self.altitude}m")
        return True
    
    def land(self) -> bool:
        """Land the drone"""
        print(f"[AIR PLATFORM] Landing from altitude {self.altitude}m...")
        self.altitude = 0.0
        self.current_position.z = 0.0
        self.is_active = False
        print(f"[AIR PLATFORM] Landed successfully")
        return True
    
    def move_to(self, coord: Coord) -> bool:
        """Fly to coordinate"""
        distance = self._calculate_distance(self.current_position, coord)
        time_needed = distance / self.speed
        
        print(f"[AIR PLATFORM] Flying from {self.current_position} to {coord}")
        print(f"[AIR PLATFORM] Distance: {distance:.2f}m, Time: {time_needed:.2f}s")
        
        self.current_position = Coord(coord.x, coord.y, coord.z)
        self.altitude = coord.z
        
        print(f"[AIR PLATFORM] Arrived at {self.current_position}")
        return True
    
    def adjust_course(self, vector: Dict[str, float]) -> bool:
        """Adjust flight course"""
        print(f"[AIR PLATFORM] Adjusting course by vector: {vector}")
        
        self.current_position.x += vector.get('x', 0)
        self.current_position.y += vector.get('y', 0)
        
        if 'z' in vector:
            new_altitude = self.altitude + vector['z']
            if 0 <= new_altitude <= self.max_altitude:
                self.altitude = new_altitude
                self.current_position.z = new_altitude
                print(f"[AIR PLATFORM] Altitude adjusted to {self.altitude}m")
        
        return True
    
    def hold_position(self) -> bool:
        """Hover in place"""
        print(f"[AIR PLATFORM] Hovering at {self.current_position}")
        return True
    
    def _calculate_distance(self, pos1: Coord, pos2: Coord) -> float:
        """Calculate 3D distance"""
        return math.sqrt(
            (pos2.x - pos1.x)**2 + 
            (pos2.y - pos1.y)**2 + 
            (pos2.z - pos1.z)**2
        )