from typing import Dict, Any

from drones.template.base import DroneMission
from .base import FailSafeHandler


class AdjustAltitudeHandler(FailSafeHandler):
    """Handler for adjusting altitude/depth to avoid issues"""
    
    def can_handle(self, issue: Dict[str, Any]) -> bool:
        """Can handle altitude-related issues"""
        issue_type = issue.get('type', '')
        return issue_type in ['weather', 'turbulence', 'visibility', 'waves']
    
    def process(self, mission: 'DroneMission', issue: Dict[str, Any]) -> bool:
        """Attempt to adjust altitude"""
        print(f"[ALTITUDE HANDLER] Attempting altitude adjustment for: {issue.get('type')}")
        
        issue_type = issue.get('type')
        severity = issue.get('severity', 0.5)
        
        if issue_type == 'weather' or issue_type == 'turbulence':
            # Go higher for air drones
            adjustment = 30.0 * severity
            print(f"[ALTITUDE HANDLER] Increasing altitude by {adjustment}m")
            mission.controller.adjust_course({'z': adjustment})
            return True
        
        elif issue_type == 'waves':
            # Go deeper for sea drones
            adjustment = -20.0 * severity
            print(f"[ALTITUDE HANDLER] Increasing depth by {abs(adjustment)}m")
            mission.controller.adjust_course({'z': adjustment})
            return True
        
        elif issue_type == 'visibility':
            # Minor altitude adjustment might help
            print(f"[ALTITUDE HANDLER] Adjusting altitude for better visibility")
            mission.controller.adjust_course({'z': 15.0})
            return True
        
        return False