from abc import ABC, abstractmethod
from typing import Dict, Any, List
from ..config.mission_config import MissionConfig
from ..bridge.controller import DroneController
from ..environment.base import Environment
from ..strategy.base import ReactionStrategy
from ..cor.base import FailSafeHandler
from ..observer.events import EnvironmentEvent


class DroneMission(ABC):
    """Template Method pattern for drone missions"""
    
    def __init__(
        self,
        config: MissionConfig,
        controller: DroneController,
        environment: Environment,
        reaction_strategy: ReactionStrategy,
        failsafe_chain: FailSafeHandler
    ):
        self.config = config
        self.controller = controller
        self.environment = environment
        self.reaction_strategy = reaction_strategy
        self.failsafe_chain = failsafe_chain
        
        self.status = "INITIALIZED"
        self.mission_data: Dict[str, Any] = {}
        self.events_received: List[EnvironmentEvent] = []
        self.requires_reaction = False
        self.mission_log: List[str] = []
    
    def execute_mission(self) -> Dict[str, Any]:
        """Template method - defines mission workflow"""
        print(f"\n{'='*60}")
        print(f"MISSION START: {self.config.mission_type} ({self.config.mission_id})")
        print(f"{'='*60}\n")
        
        try:
            self.load_config()
            
            self.setup_event_subscriptions()
            
            self.analyze_environment()
            
            if not self.preflight_check():
                return self._abort_mission("Preflight check failed")
            
            self.navigate_to_area()
            
            self.perform_payload_action()
            
            reaction_count = 0
            max_reactions = 5
            while self.requires_reaction and reaction_count < max_reactions:
                env_reading = self.environment.sample()
                self.react_to_environment(env_reading)
                reaction_count += 1
                self.requires_reaction = reaction_count < max_reactions and len(self.events_received) > 0
            
            self.collect_and_store_data()
            
            self.return_to_base()
            
            self.postprocess_results()
            
            self.status = "COMPLETED"
            print(f"\n{'='*60}")
            print(f"MISSION COMPLETED: {self.config.mission_type}")
            print(f"{'='*60}\n")
            
            return self._generate_result()
        
        except Exception as e:
            print(f"[MISSION ERROR] {e}")
            return self._abort_mission(str(e))
    
    def load_config(self):
        """Step 1: Load mission configuration"""
        print("[STEP 1] Loading configuration...")
        print(f" 	Mission Type: {self.config.mission_type}")
        print(f" 	Platform: {self.config.platform_type}")
        print(f" 	Mode: {self.config.mode}")
        print(f" 	Target Area: {self.config.target_area}")
        self._log("Configuration loaded")
    
    def setup_event_subscriptions(self):
        """Step 2: Subscribe to environment events"""
        print("[STEP 2] Setting up environment event subscriptions...")
        self.environment.subscribe(self._on_environment_event)
        self.environment.start()
        self._log("Event subscriptions configured")
    
    def analyze_environment(self):
        """Step 3: Analyze initial environment conditions"""
        print("[STEP 3] Analyzing environment...")
        reading = self.environment.sample()
        print(f" 	Environment readings: {reading}")
        self.mission_data['initial_environment'] = reading
        self._log("Environment analyzed")
    
    def preflight_check(self) -> bool:
        """Step 4: Perform preflight checks"""
        print("[STEP 4] Performing preflight check...")
        print(" 	Preflight check passed")
        self._log("Preflight check completed")
        return True
    
    def navigate_to_area(self):
        """Step 5: Navigate to target area"""
        print("[STEP 5] Navigating to target area...")
        
        self.controller.start()
        
        success = self.controller.goto(self.config.target_area)
        
        if not success:
            issue = {"type": "navigation_blocked", "severity": 0.8}
            self.failsafe_chain.handle(self, issue)
        
        self._log(f"Navigated to {self.config.target_area}")
    
    @abstractmethod
    def perform_payload_action(self):
        """Step 6: Perform mission-specific payload action"""
        pass
    
    def react_to_environment(self, reading: Dict[str, Any]):
        """Step 7: React to environment changes"""
        if len(self.events_received) > 0:
            print(f"[STEP 7] Reacting to environment ({len(self.events_received)} events)...")
            self.reaction_strategy.react(self, reading)
            self.events_received.clear()
    
    @abstractmethod
    def collect_and_store_data(self):
        """Step 8: Collect mission data"""
        pass
    
    def return_to_base(self):
        """Step 9: Return to base"""
        print("[STEP 9] Returning to base...")
        success = self.controller.goto(self.config.base_area)
        
        if not success:
            issue = {"type": "navigation_blocked", "severity": 0.5}
            self.failsafe_chain.handle(self, issue)
        
        self.controller.stop()
        self._log("Returned to base")
    
    def postprocess_results(self):
        """Step 10: Postprocess mission results"""
        print("[STEP 10] Postprocessing results...")
        self.mission_data['mission_log'] = self.mission_log
        self.mission_data['events_processed'] = len(self.mission_log)
        self._log("Results postprocessed")
    
    def _on_environment_event(self, event: EnvironmentEvent):
        """Handle environment event"""
        print(f"[EVENT] {event.event_type.value} - Severity: {event.severity}")
        self.events_received.append(event)
        self.requires_reaction = True
        
        if event.is_critical():
            issue = {
                "type": event.event_type.value,
                "severity": event.severity,
                "data": event.data
            }
            self.failsafe_chain.handle(self, issue)
    
    def _log(self, message: str):
        """Log mission action"""
        self.mission_log.append(f"[{self.config.mission_type}] {message}")
    
    def _generate_result(self) -> Dict[str, Any]:
            """Generate mission result, including drone metadata."""
            
            platform = self.controller.implementor
            
            drone_info = {
                'drone_type': platform.drone_type, 
                'battery_level': getattr(platform, 'battery_level', None), 
                'current_position': str(platform.current_position),
            }
            
            return {
                "mission_id": self.config.mission_id,
                "mission_type": self.config.mission_type,
                "status": self.status,
                "data": self.mission_data,
                "drone_info": drone_info
            }
    
    def _abort_mission(self, reason: str) -> Dict[str, Any]:
        """Abort mission"""
        print(f"\n[MISSION ABORTED] Reason: {reason}\n")
        self.status = "ABORTED"
        return self._generate_result()