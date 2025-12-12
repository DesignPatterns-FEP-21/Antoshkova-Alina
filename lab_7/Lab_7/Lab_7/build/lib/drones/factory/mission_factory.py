from typing import Dict, Any
from ..config.mission_config import MissionConfig, Coord
from ..bridge.controller import DroneController
from ..bridge.air import AirPlatform
from ..bridge.sea import SeaPlatform
from ..bridge.surface import SurfacePlatform
from ..environment.air_env import AirEnvironment
from ..environment.sea_env import SeaEnvironment
from ..environment.surface_env import SurfaceEnvironment
from ..strategy.wind_reaction import WindReaction
from ..strategy.wave_reaction import WaveReaction
from ..strategy.crack_reaction import CrackReaction
from ..cor.reroute_handler import ReRouteHandler
from ..cor.adjust_altitude_handler import AdjustAltitudeHandler
from ..cor.swarm_reassign_handler import SwarmReassignHandler
from ..cor.emergency_land_handler import EmergencyLandHandler
from ..observer.event_bus import EventBus
from ..missions.sea_exploration import SeaExplorationMission
from ..missions.agriculture import AgricultureMission
from ..missions.defects_detection import DefectsDetectionMission
from ..missions.criminal_search import CriminalSearchMission
from ..missions.medical_delivery import MedicalDeliveryMission


class MissionFactory:
    """Factory for creating complete mission systems"""
    
    def create_from_dict(self, config_dict: Dict[str, Any]):
        """Create mission from configuration dictionary"""
        config = self._parse_config(config_dict)
        
        event_bus = EventBus()
        
        environment = self._create_environment(config.environment_type, event_bus)
        
        platform = self._create_platform(config.platform_type)

        unique_drone_map = {
            "SeaExploration": "SeaExplorationDrone",
            "Agriculture": "AgricultureSurfaceDrone",
            "DefectsDetection": "DefectsDetectionAirDrone", 
            "CriminalSearch": "CriminalSearchAirDrone",    
            "MedicalDelivery": "MedicalDeliveryAirDrone", 
        }
        
        new_drone_type = unique_drone_map.get(config.mission_type, platform.drone_type)
        platform.drone_type = new_drone_type
        
        controller = DroneController(platform)
        
        if config.mode == "swarm":
            controller.set_swarm()
        else:
            controller.set_single()
        
        strategy = self._create_strategy(config.environment_type)
        
        failsafe_chain = self._create_failsafe_chain()
        
        mission = self._create_mission(
            config.mission_type,
            config,
            controller,
            environment,
            strategy,
            failsafe_chain
        )
        
        mission.drone = platform

        return mission
    
    def _parse_config(self, config_dict: Dict[str, Any]) -> MissionConfig:
        """Parse configuration dictionary into MissionConfig"""
        target_area = config_dict.get('target_area', {})
        base_area = config_dict.get('base_area', {})
        
        return MissionConfig(
            mission_id=config_dict.get('mission_id', 'MISSION_001'),
            mission_type=config_dict.get('mission_type', 'SeaExploration'),
            environment_type=config_dict.get('environment_type', 'sea'),
            platform_type=config_dict.get('platform_type', 'sea'),
            mode=config_dict.get('mode', 'single'),
            target_area=Coord(
                x=target_area.get('x', 100.0),
                y=target_area.get('y', 100.0),
                z=target_area.get('z', -20.0)
            ),
            base_area=Coord(
                x=base_area.get('x', 0.0),
                y=base_area.get('y', 0.0),
                z=base_area.get('z', 0.0)
            ),
            thresholds=config_dict.get('thresholds', {}),
            behavior_params=config_dict.get('behavior_params', {})
        )
    
    def _create_environment(self, env_type: str, event_bus: EventBus):
        """Create appropriate environment"""
        env_map = {
            'air': AirEnvironment,
            'sea': SeaEnvironment,
            'surface': SurfaceEnvironment
        }
        
        env_class = env_map.get(env_type.lower(), AirEnvironment)
        return env_class(event_bus)
    
    def _create_platform(self, platform_type: str):
        """Create appropriate movement platform"""
        platform_map = {
            'air': AirPlatform,
            'sea': SeaPlatform,
            'surface': SurfacePlatform
        }
        
        platform_class = platform_map.get(platform_type.lower(), AirPlatform)
        return platform_class()
    
    def _create_strategy(self, env_type: str):
        """Create appropriate reaction strategy"""
        strategy_map = {
            'air': WindReaction,
            'sea': WaveReaction,
            'surface': CrackReaction
        }
        
        strategy_class = strategy_map.get(env_type.lower(), WindReaction)
        return strategy_class()
    
    def _create_failsafe_chain(self):
        """Create chain of responsibility for fail-safe handling"""
        # Create handlers
        reroute = ReRouteHandler()
        altitude = AdjustAltitudeHandler()
        swarm = SwarmReassignHandler()
        emergency = EmergencyLandHandler()
        
        reroute.set_next(altitude).set_next(swarm).set_next(emergency)
        
        return reroute
    
    def _create_mission(
        self,
        mission_type: str,
        config: MissionConfig,
        controller: DroneController,
        environment,
        strategy,
        failsafe_chain
    ):
        """Create appropriate mission"""
        mission_map = {
            'SeaExploration': SeaExplorationMission,
            'Agriculture': AgricultureMission,
            'DefectsDetection': DefectsDetectionMission,
            'CriminalSearch': CriminalSearchMission,
            'MedicalDelivery': MedicalDeliveryMission
        }
        
        mission_class = mission_map.get(mission_type, SeaExplorationMission)
        return mission_class(
            config=config,
            controller=controller,
            environment=environment,
            reaction_strategy=strategy,
            failsafe_chain=failsafe_chain
        )