from abc import ABC, abstractmethod
from typing import Dict, Any
from ..config.mission_config import Coord


class MovementImplementor(ABC):
    """Bridge pattern - implementation side for movement"""
    
    def __init__(self):
        self.current_position = Coord(0, 0, 0)
        self.is_active = False
        self.mode = "single"  
    
    @abstractmethod
    def takeoff(self) -> bool:
        """Start movement system"""
        pass
    
    @abstractmethod
    def land(self) -> bool:
        """Stop movement system"""
        pass
    
    @abstractmethod
    def move_to(self, coord: Coord) -> bool:
        """Move to specific coordinate"""
        pass
    
    @abstractmethod
    def adjust_course(self, vector: Dict[str, float]) -> bool:
        """Adjust course by vector"""
        pass
    
    @abstractmethod
    def hold_position(self) -> bool:
        """Hold current position"""
        pass
    
    def set_mode(self, mode: str):
        """Set single or swarm mode"""
        self.mode = mode
    
    def broadcast(self, message: str):
        """Broadcast message in swarm mode"""
        if self.mode == "swarm":
            print(f"[SWARM BROADCAST] {message}")
    
    def get_status(self) -> Dict[str, Any]:
        """Get current status"""
        return {
            "position": str(self.current_position),
            "active": self.is_active,
            "mode": self.mode
        }