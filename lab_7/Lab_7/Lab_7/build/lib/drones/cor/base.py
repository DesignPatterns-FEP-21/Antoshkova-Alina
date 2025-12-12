from abc import ABC, abstractmethod
from typing import Optional, Dict, Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..template.base import DroneMission


class FailSafeHandler(ABC):
    """Chain of Responsibility base handler for fail-safe mechanisms"""
    
    def __init__(self):
        self._next_handler: Optional['FailSafeHandler'] = None
    
    def set_next(self, handler: 'FailSafeHandler') -> 'FailSafeHandler':
        """Set the next handler in the chain"""
        self._next_handler = handler
        return handler
    
    def handle(self, mission: 'DroneMission', issue: Dict[str, Any]) -> bool:
        """
        Handle the issue or pass to next handler
        Returns True if issue was resolved, False otherwise
        """
        if self.can_handle(issue):
            return self.process(mission, issue)
        elif self._next_handler:
            print(f"[{self.__class__.__name__}] Passing to next handler")
            return self._next_handler.handle(mission, issue)
        else:
            print(f"[{self.__class__.__name__}] No handler could resolve the issue")
            return False
    
    @abstractmethod
    def can_handle(self, issue: Dict[str, Any]) -> bool:
        """Check if this handler can process the issue"""
        pass
    
    @abstractmethod
    def process(self, mission: 'DroneMission', issue: Dict[str, Any]) -> bool:
        """Process the issue"""
        pass