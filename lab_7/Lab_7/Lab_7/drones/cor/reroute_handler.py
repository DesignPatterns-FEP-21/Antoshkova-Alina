from typing import Dict, Any

from drones.template.base import DroneMission
from .base import FailSafeHandler
from ..config.mission_config import Coord


class ReRouteHandler(FailSafeHandler):
    """Handler for rerouting around obstacles or restricted areas"""
    
    def can_handle(self, issue: Dict[str, Any]) -> bool:
        """Can handle navigation and obstacle issues"""
        issue_type = issue.get('type', '')
        return issue_type in ['navigation_blocked', 'obstacle', 'restricted_area']
    
    def process(self, mission: 'DroneMission', issue: Dict[str, Any]) -> bool:
        """Attempt to reroute"""
        print(f"[REROUTE HANDLER] Attempting to reroute around issue: {issue.get('type')}")
        
        severity = issue.get('severity', 0.5)
        
        if severity < 0.7:
            print("[REROUTE HANDLER] Minor obstacle - adjusting course")
            mission.controller.adjust_course({'x': 10.0, 'y': 10.0})
            return True
        else:
            print("[REROUTE HANDLER] Major obstacle - cannot reroute safely")
            return False