from typing import Dict
from .base import MovementImplementor
from ..config.mission_config import Coord


class DroneController:
    """Bridge pattern - abstraction side for drone control"""
    
    def __init__(self, implementor: MovementImplementor):
        self.implementor = implementor
        self.retry_count = 0
        self.max_retries = 3
    
    def goto(self, coord: Coord, retries: int = 3) -> bool:
        """Go to coordinate with retry logic"""
        self.max_retries = retries
        
        for attempt in range(retries):
            try:
                success = self.implementor.move_to(coord)
                if success:
                    self.retry_count = 0
                    return True
                else:
                    print(f"[CONTROLLER] Attempt {attempt + 1} failed")
            except Exception as e:
                print(f"[CONTROLLER] Error on attempt {attempt + 1}: {e}")
        
        print(f"[CONTROLLER] Failed to reach {coord} after {retries} attempts")
        return False
    
    def adjust_course(self, vector: Dict[str, float]) -> bool:
        """Adjust movement course"""
        return self.implementor.adjust_course(vector)
    
    def set_swarm(self):
        """Enable swarm mode"""
        print("[CONTROLLER] Enabling swarm mode")
        self.implementor.set_mode("swarm")
    
    def set_single(self):
        """Enable single mode"""
        print("[CONTROLLER] Enabling single mode")
        self.implementor.set_mode("single")
    
    def start(self) -> bool:
        """Start movement system"""
        return self.implementor.takeoff()
    
    def stop(self) -> bool:
        """Stop movement system"""
        return self.implementor.land()
    
    def hold(self) -> bool:
        """Hold current position"""
        return self.implementor.hold_position()
    
    def broadcast(self, message: str):
        """Broadcast to swarm"""
        self.implementor.broadcast(message)
    
    def get_position(self) -> Coord:
        """Get current position"""
        return self.implementor.current_position
    
    def get_status(self) -> Dict:
        """Get controller status"""
        return self.implementor.get_status()