from abc import ABC, abstractmethod
from typing import Dict, Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..template.base import DroneMission


class ReactionStrategy(ABC):
    """Strategy pattern for reacting to environment changes"""
    
    @abstractmethod
    def react(self, mission: 'DroneMission', reading: Dict[str, Any]) -> bool:
        """
        React to environment reading
        Returns True if reaction was successful, False if mission should abort
        """
        pass
    
    def _log_reaction(self, message: str):
        """Log reaction action"""
        print(f"[REACTION STRATEGY] {message}")