from abc import ABC, abstractmethod
from typing import Dict, Any, Callable
import random
import time
from ..observer.events import EnvironmentEvent
from ..observer.event_bus import EventBus


class Environment(ABC):
    """Base class for environment simulation"""
    
    def __init__(self, event_bus: EventBus):
        self.event_bus = event_bus
        self.is_running = False
        self.current_readings: Dict[str, Any] = {}
    
    @abstractmethod
    def sample(self) -> Dict[str, Any]:
        """Get current environment readings"""
        pass
    
    def subscribe(self, callback: Callable[[EnvironmentEvent], None]):
        """Subscribe to environment events"""
        self.event_bus.subscribe(callback)
    
    def start(self):
        """Start environment simulation"""
        self.is_running = True
        print(f"[{self.__class__.__name__}] Environment simulation started")
    
    def stop(self):
        """Stop environment simulation"""
        self.is_running = False
        print(f"[{self.__class__.__name__}] Environment simulation stopped")
    
    def _publish_event(self, event: EnvironmentEvent):
        """Publish event to subscribers"""
        if self.is_running:
            self.event_bus.publish(event)
    
    def _random_fluctuation(self, base_value: float, variance: float) -> float:
        """Add random fluctuation to a value"""
        return base_value + random.uniform(-variance, variance)