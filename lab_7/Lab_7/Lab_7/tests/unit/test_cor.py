import pytest
from drones.cor.reroute_handler import ReRouteHandler
from drones.cor.adjust_altitude_handler import AdjustAltitudeHandler
from drones.cor.swarm_reassign_handler import SwarmReassignHandler
from drones.cor.emergency_land_handler import EmergencyLandHandler
from drones.factory.mission_factory import MissionFactory
from drones.factory.config_loader import ConfigLoader


class MockMission:
    """Mock mission for testing"""
    def __init__(self, mode="single"):
        self.config = type('obj', (object,), {'mode': mode})()
        self.status = "RUNNING"
        
        def mock_hold(self_mock):
            self.status = 'EMERGENCY_LANDED'
            return True
            
        self.controller = type('obj', (object,), {
            'adjust_course': lambda self_mock, v: True,
            'hold': mock_hold,
            'stop': lambda self_mock: True,
            'broadcast': lambda self_mock, m: None 
        })()


class TestReRouteHandler:
    """Test ReRouteHandler"""
    
    def test_can_handle_navigation_issues(self):
        handler = ReRouteHandler()
        
        assert handler.can_handle({'type': 'navigation_blocked'}) == True
        assert handler.can_handle({'type': 'obstacle'}) == True
        assert handler.can_handle({'type': 'restricted_area'}) == True
        assert handler.can_handle({'type': 'weather'}) == False
    
    def test_process_minor_obstacle(self):
        handler = ReRouteHandler()
        mission = MockMission()
        
        issue = {'type': 'obstacle', 'severity': 0.5}
        result = handler.process(mission, issue)
        
        assert result == True
    
    def test_process_major_obstacle(self):
        handler = ReRouteHandler()
        mission = MockMission()
        
        issue = {'type': 'obstacle', 'severity': 0.9}
        result = handler.process(mission, issue)
        
        assert result == False


class TestAdjustAltitudeHandler:
    """Test AdjustAltitudeHandler"""
    
    def test_can_handle_altitude_issues(self):
        handler = AdjustAltitudeHandler()
        
        assert handler.can_handle({'type': 'weather'}) == True
        assert handler.can_handle({'type': 'turbulence'}) == True
        assert handler.can_handle({'type': 'visibility'}) == True
        assert handler.can_handle({'type': 'waves'}) == True
        assert handler.can_handle({'type': 'obstacle'}) == False
    
    def test_process_weather_issue(self):
        handler = AdjustAltitudeHandler()
        mission = MockMission()
        
        issue = {'type': 'weather', 'severity': 0.6}
        result = handler.process(mission, issue)
        
        assert result == True
    
    def test_process_wave_issue(self):
        handler = AdjustAltitudeHandler()
        mission = MockMission()
        
        issue = {'type': 'waves', 'severity': 0.7}
        result = handler.process(mission, issue)
        
        assert result == True


class TestSwarmReassignHandler:
    """Test SwarmReassignHandler"""
    
    def test_can_handle_swarm_issues(self):
        handler = SwarmReassignHandler()
        
        assert handler.can_handle({'type': 'drone_failure'}) == True
        assert handler.can_handle({'type': 'battery_low'}) == True
        assert handler.can_handle({'type': 'communication_loss'}) == True
        assert handler.can_handle({'type': 'weather'}) == False
    
    def test_process_in_swarm_mode(self):
        handler = SwarmReassignHandler()
        mission = MockMission(mode='swarm')
        
        issue = {'type': 'battery_low', 'severity': 0.8}
        result = handler.process(mission, issue)
        
        assert result == True
    
    def test_process_not_in_swarm_mode(self):
        handler = SwarmReassignHandler()
        mission = MockMission(mode='single')
        
        issue = {'type': 'battery_low', 'severity': 0.8}
        result = handler.process(mission, issue)
        
        assert result == False


class TestEmergencyLandHandler:
    """Test EmergencyLandHandler"""
    
    def test_can_handle_everything(self):
        handler = EmergencyLandHandler()
        
        assert handler.can_handle({'type': 'any_issue'}) == True
        assert handler.can_handle({'type': 'critical_failure'}) == True
    
    def test_process_emergency(self):
        handler = EmergencyLandHandler()
        mission = MockMission()
        
        issue = {'type': 'critical_failure', 'severity': 1.0}
        result = handler.process(mission, issue)
        
        assert result == True
        assert mission.status in ['EMERGENCY_LANDED', 'CRITICAL_FAILURE']


class TestChainOfResponsibility:
    """Test complete chain"""
    
    def test_chain_setup(self):
        reroute = ReRouteHandler()
        altitude = AdjustAltitudeHandler()
        swarm = SwarmReassignHandler()
        emergency = EmergencyLandHandler()
        
        reroute.set_next(altitude).set_next(swarm).set_next(emergency)
        
        assert reroute._next_handler == altitude
        assert altitude._next_handler == swarm
        assert swarm._next_handler == emergency
        assert emergency._next_handler is None
    
    def test_chain_handles_navigation(self):
        reroute = ReRouteHandler()
        altitude = AdjustAltitudeHandler()
        swarm = SwarmReassignHandler()
        emergency = EmergencyLandHandler()
        
        reroute.set_next(altitude).set_next(swarm).set_next(emergency)
        
        mission = MockMission()
        issue = {'type': 'obstacle', 'severity': 0.5}
        
        result = reroute.handle(mission, issue)
        assert result == True
    
    def test_chain_passes_to_altitude(self):
        reroute = ReRouteHandler()
        altitude = AdjustAltitudeHandler()
        swarm = SwarmReassignHandler()
        emergency = EmergencyLandHandler()
        
        reroute.set_next(altitude).set_next(swarm).set_next(emergency)
        
        mission = MockMission()
        issue = {'type': 'weather', 'severity': 0.6}
        
        result = reroute.handle(mission, issue)
        assert result == True
    
    def test_chain_reaches_emergency(self):
        reroute = ReRouteHandler()
        altitude = AdjustAltitudeHandler()
        swarm = SwarmReassignHandler()
        emergency = EmergencyLandHandler()
        
        reroute.set_next(altitude).set_next(swarm).set_next(emergency)
        
        mission = MockMission(mode='single')
        issue = {'type': 'critical_failure', 'severity': 1.0}
        
        result = reroute.handle(mission, issue)
        assert result == True


class TestFactoryCreatesChain:
    """Test that factory creates proper chain"""
    
    def test_factory_creates_chain(self):
        factory = MissionFactory()
        chain = factory._create_failsafe_chain()
        
        assert chain is not None
        
        assert isinstance(chain, ReRouteHandler)
        
        assert chain._next_handler is not None