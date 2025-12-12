import pytest
from drones.factory.mission_factory import MissionFactory
from drones.factory.config_loader import ConfigLoader
from unittest.mock import MagicMock, patch
import time


class TestTemplateMethodStepOrder:
    """Test that template method executes steps in correct order"""
    
    def test_mission_workflow_order(self):
        """Test that mission executes all steps in order"""
        factory = MissionFactory()
        config = ConfigLoader.get_example_config("SeaExploration")
        mission = factory.create_from_dict(config)
        
        called_methods = []
        
        original_methods = {}
        methods_to_track = [
            'load_config',
            'setup_event_subscriptions',
            'analyze_environment',
            'preflight_check',
            'navigate_to_area',
            'perform_payload_action',
            'collect_and_store_data',
            'return_to_base',
            'postprocess_results'
        ]
        
        for method_name in methods_to_track:
            original_method = getattr(mission, method_name)
            original_methods[method_name] = original_method
            
            def make_wrapper(name, orig):
                def wrapper(*args, **kwargs):
                    called_methods.append(name)
                    return orig(*args, **kwargs)
                return wrapper
            
            setattr(mission, method_name, make_wrapper(method_name, original_method))
        
        result = mission.execute_mission()
        
        expected_order = [
            'load_config',
            'setup_event_subscriptions',
            'analyze_environment',
            'preflight_check',
            'navigate_to_area',
            'perform_payload_action',
            'collect_and_store_data',
            'return_to_base',
            'postprocess_results'
        ]
        
        for expected_method in expected_order:
            assert expected_method in called_methods, f"{expected_method} was not called"
        
        for i, expected_method in enumerate(expected_order):
            actual_index = called_methods.index(expected_method)
            if i > 0:
                prev_method = expected_order[i-1]
                prev_index = called_methods.index(prev_method)
                assert actual_index > prev_index, f"{expected_method} called before {prev_method}"


class TestTemplateMethodAbstractMethods:
    """Test that abstract methods must be implemented"""
    
    def test_sea_exploration_implements_abstract_methods(self):
        from drones.missions.sea_exploration import SeaExplorationMission
        
        factory = MissionFactory()
        config = ConfigLoader.get_example_config("SeaExploration")
        mission = factory.create_from_dict(config)
        
        assert isinstance(mission, SeaExplorationMission)
        assert hasattr(mission, 'perform_payload_action')
        assert hasattr(mission, 'collect_and_store_data')
    
    def test_agriculture_implements_abstract_methods(self):
        from drones.missions.agriculture import AgricultureMission
        
        factory = MissionFactory()
        config = ConfigLoader.get_example_config("Agriculture")
        mission = factory.create_from_dict(config)
        
        assert isinstance(mission, AgricultureMission)
        assert hasattr(mission, 'perform_payload_action')
        assert hasattr(mission, 'collect_and_store_data')
    
    def test_all_missions_implement_template(self):
        from drones.template.base import DroneMission
        
        mission_types = ["SeaExploration", "Agriculture", "DefectsDetection", 
                         "FirePatrol", "MiningSurvey"]
        
        factory = MissionFactory()
        
        for mission_type in mission_types:
            config = ConfigLoader.get_example_config(mission_type)
            mission = factory.create_from_dict(config)
            
            assert isinstance(mission, DroneMission)


class TestTemplateMethodHooks:
    """Test template method hook methods"""
    
    def test_preflight_check_can_abort_mission(self):
        """Test that failed preflight check aborts mission"""
        factory = MissionFactory()
        config = ConfigLoader.get_example_config("SeaExploration")
        mission = factory.create_from_dict(config)
        
        mission.preflight_check = lambda: False
        
        result = mission.execute_mission()
        
        assert result['status'] == 'ABORTED'
    
    def test_mission_data_accumulated(self):
        """Test that mission data is accumulated during execution"""
        factory = MissionFactory()
        config = ConfigLoader.get_example_config("Agriculture")
        mission = factory.create_from_dict(config)
        
        result = mission.execute_mission()
        
        assert 'data' in result
        assert isinstance(result['data'], dict)
        assert len(result['data']) > 0


class TestMissionConfiguration:
    """Test mission configuration loading"""
    
    def test_load_config_sets_mission_properties(self):
        factory = MissionFactory()
        config = ConfigLoader.get_example_config("SeaExploration")
        mission = factory.create_from_dict(config)
        
        assert mission.config.mission_id == config['mission_id']
        assert mission.config.mission_type == config['mission_type']
        assert mission.config.mode == config['mode']
    
    def test_thresholds_applied(self):
        factory = MissionFactory()
        config = ConfigLoader.get_example_config("Agriculture")
        mission = factory.create_from_dict(config)
        
        assert 'max_wind_speed' in mission.config.thresholds
        assert isinstance(mission.config.thresholds['max_wind_speed'], float)


class TestMissionStatus:
    """Test mission status tracking"""
    
    def test_initial_status_is_initialized(self):
        factory = MissionFactory()
        config = ConfigLoader.get_example_config("SeaExploration")
        mission = factory.create_from_dict(config)
        
        assert mission.status == "INITIALIZED"
    
    def test_completed_mission_has_completed_status(self):
        factory = MissionFactory()
        config = ConfigLoader.get_example_config("SeaExploration")
        mission = factory.create_from_dict(config)
        
        result = mission.execute_mission()
        
        if result['status'] != 'ABORTED':
            assert result['status'] == 'COMPLETED'


class TestEventHandling:
    """Test event subscription and handling"""
    
    def test_mission_subscribes_to_events(self):
        factory = MissionFactory()
        config = ConfigLoader.get_example_config("Agriculture")
        mission = factory.create_from_dict(config)
        
        mission.setup_event_subscriptions()
        mission.environment.start()
        
        assert len(mission.environment.event_bus._subscribers) > 0
    
    def test_mission_receives_events(self):
        from drones.observer.events import EnvironmentEvent, EventType
        
        factory = MissionFactory()
        config = ConfigLoader.get_example_config("Agriculture")
        mission = factory.create_from_dict(config)
        
        mission.setup_event_subscriptions()
        mission.environment.start()
        
        event = EnvironmentEvent(
            event_type=EventType.WIND_CHANGE,
            severity=0.9,
            data={'wind_speed': 20.0},
            timestamp=time.time()
        )
        
        mission.environment.event_bus.publish(event)
        
        assert len(mission.events_received) > 0


class TestMissionPolymorphism:
    """Test that all mission types work polymorphically"""
    
    def test_all_missions_execute_successfully(self):
        mission_types = ["SeaExploration", "Agriculture", "DefectsDetection",
                         "FirePatrol", "MiningSurvey"]
        
        factory = MissionFactory()
        
        for mission_type in mission_types:
            config = ConfigLoader.get_example_config(mission_type)
            mission = factory.create_from_dict(config)
            
            result = mission.execute_mission()
            
            assert 'status' in result
            assert 'mission_id' in result
            assert result['status'] in ['COMPLETED', 'ABORTED']
    
    def test_missions_return_consistent_result_format(self):
        """Test all missions return same result structure"""
        mission_types = ["SeaExploration", "Agriculture"]
        
        factory = MissionFactory()
        results = []
        
        for mission_type in mission_types:
            config = ConfigLoader.get_example_config(mission_type)
            mission = factory.create_from_dict(config)
            result = mission.execute_mission()
            results.append(result)
        
        common_keys = set(results[0].keys())
        for result in results[1:]:
            assert set(result.keys()) == common_keys