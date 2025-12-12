from typing import Callable, List
from .events import EnvironmentEvent


class EventBus:
    """Centralized event bus for publishing and subscribing to events"""
    
    def __init__(self):
        self._subscribers: List[Callable[[EnvironmentEvent], None]] = []
    
    def subscribe(self, callback: Callable[[EnvironmentEvent], None]):
        """Subscribe to events"""
        if callback not in self._subscribers:
            self._subscribers.append(callback)
    
    def unsubscribe(self, callback: Callable[[EnvironmentEvent], None]):
        """Unsubscribe from events"""
        if callback in self._subscribers:
            self._subscribers.remove(callback)
    
    def publish(self, event: EnvironmentEvent):
        """Publish event to all subscribers"""
        for subscriber in self._subscribers:
            try:
                subscriber(event)
            except Exception as e:
                print(f"Error in subscriber: {e}")
    
    def clear(self):
        """Clear all subscribers"""
        self._subscribers.clear()