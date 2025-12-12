from typing import Dict, Any

from drones.template.base import DroneMission
from .base import FailSafeHandler


class EmergencyLandHandler(FailSafeHandler):
    """Last resort handler - emergency landing/surfacing"""
    
    def can_handle(self, issue: Dict[str, Any]) -> bool:
        """This is the last handler - handles everything"""
        return True
    
    def process(self, mission: 'DroneMission', issue: Dict[str, Any]) -> bool:
        """Perform emergency landing"""
        print(f"[EMERGENCY HANDLER] CRITICAL: Initiating emergency procedure")
        print(f"[EMERGENCY HANDLER] Issue: {issue.get('type')} - Severity: {issue.get('severity')}")
        
        mission.controller.hold()
        print("[EMERGENCY HANDLER] Operations halted")
        
        print("[EMERGENCY HANDLER] Attempting emergency landing/surfacing")
        success = mission.controller.stop()
        
        if success:
            print("[EMERGENCY HANDLER] Emergency procedure completed successfully")
            mission.status = "EMERGENCY_LANDED"
            return True
        else:
            print("[EMERGENCY HANDLER] Emergency procedure failed - drone may be lost")
            mission.status = "CRITICAL_FAILURE"
            return False