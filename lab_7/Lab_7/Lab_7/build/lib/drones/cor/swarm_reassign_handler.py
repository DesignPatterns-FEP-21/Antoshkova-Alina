from typing import Dict, Any

from drones.template.base import DroneMission
from .base import FailSafeHandler


class SwarmReassignHandler(FailSafeHandler):
    """Last resort handler - emergency landing/surfacing"""
    
    def can_handle(self, issue: Dict[str, Any]) -> bool:
        """Handles issues related to drone failure and reassignment in swarm mode."""
        
        issue_type = issue.get('type')
        return issue_type in ['drone_failure', 'battery_low', 'communication_loss']
    
    def process(self, mission: 'DroneMission', issue: Dict[str, Any]) -> bool:
        """Attempt to reassign tasks within the swarm"""
        
        issue_type = issue.get('type')

        if mission.config.mode == 'swarm':
            print(f"[SWARM HANDLER] Reassigning tasks due to {issue_type} in swarm mode.")
            return True
        else:
            print(f"[SWARM HANDLER] Cannot reassign. Mission is in single mode. Passing to next handler.")
            
            return False 