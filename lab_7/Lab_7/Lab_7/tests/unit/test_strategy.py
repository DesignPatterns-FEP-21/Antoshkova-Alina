import pytest
from typing import Dict, Any
import math

from drones.strategy.crack_reaction import CrackReaction
from drones.strategy.wave_reaction import WaveReaction
from drones.strategy.wind_reaction import WindReaction


class MockMission:
    """Mock mission for testing reaction strategies"""
    def __init__(self, max_roughness=5.0, max_wave=3.0, max_wind=15.0):
        self.config = type('Config', (object,), {
            'thresholds': {
                'max_terrain_roughness': max_roughness,
                'max_wave_height': max_wave,
                'max_wind_speed': max_wind
            }
        })()
        
        self.controller = type('Controller', (object,), {
            'adjust_course': lambda self_mock, coords: self._record_call('adjust_course', coords),
            'hold': lambda self_mock: self._record_call('hold'),
            'stop': lambda self_mock: self._record_call('stop'),
        })()
        
        self.call_log = []

    def _record_call(self, method: str, args: Any = None):
        """Internal method to log controller calls"""
        self.call_log.append({'method': method, 'args': args})

class TestCrackReaction:
    """Tests for CrackReaction strategy"""
    
    def test_01_obstacle_detection_holds_and_reroutes(self, capsys):
        """Тест: виявлення перешкоди -> hold() та adjust_course()"""
        strategy = CrackReaction()
        mission = MockMission()
        reading = {'obstacle_detected': True, 'terrain_roughness': 0}
        
        result = strategy.react(mission, reading)
        
        assert result is True
        assert any(log['method'] == 'hold' for log in mission.call_log)
        assert any(log['method'] == 'adjust_course' and log['args'] == {'x': 5.0, 'y': 5.0} for log in mission.call_log)
        
    def test_02_high_roughness_reduces_speed(self, capsys):
        """Тест: висока шорсткість (roughness) -> hold()"""
        strategy = CrackReaction()
        mission = MockMission(max_roughness=5.0) 
        reading = {'obstacle_detected': False, 'terrain_roughness': 7.5}
        
        result = strategy.react(mission, reading)
        
        assert result is True
        assert any(log['method'] == 'hold' for log in mission.call_log)
        assert not any(log['method'] == 'adjust_course' for log in mission.call_log)

class TestWaveReaction:
    """Tests for WaveReaction strategy"""

    def test_03_high_waves_dives_deeper(self, capsys):
        """Тест: високі хвилі -> adjust_course (занурення)"""
        strategy = WaveReaction()
        mission = MockMission(max_wave=3.0) 
        reading = {'wave_height': 5.0, 'current_speed': 0}
        
        result = strategy.react(mission, reading)
        
        assert result is True
        expected_adjustment = {'z': -25.0}
        assert any(log['method'] == 'adjust_course' and log['args'] == expected_adjustment for log in mission.call_log)
        assert not any(log['method'] == 'hold' for log in mission.call_log)

    def test_04_strong_current_compensates_course(self, capsys):
        """Тест: сильна течія -> adjust_course (компенсація)"""
        strategy = WaveReaction()
        mission = MockMission()
        reading = {'wave_height': 1.0, 'current_speed': 2.0, 'current_direction': 90} 
        
        result = strategy.react(mission, reading)
        
        assert result is True
        
        adjust_log = next((log for log in mission.call_log if log['method'] == 'adjust_course'), None)
        assert adjust_log is not None
        assert adjust_log['args']['x'] == pytest.approx(0.0) 
        assert adjust_log['args']['y'] == pytest.approx(-1.0) 

class TestWindReaction:
    """Tests for WindReaction strategy"""

    def test_05_high_wind_increases_altitude(self, capsys):
        """Тест: сильний вітер -> hold() та adjust_course (висота та компенсація)"""
        strategy = WindReaction()
        mission = MockMission(max_wind=15.0) 
        reading = {'wind_speed': 20.0, 'wind_direction': 180} 
        
        result = strategy.react(mission, reading)
        
        assert result is True
        
        assert any(log['method'] == 'hold' for log in mission.call_log)

        altitude_log = next((log for log in mission.call_log if log['method'] == 'adjust_course' and 'z' in log['args']), None)
        assert altitude_log is not None
        assert altitude_log['args']['z'] == 40.0
        
        compensation_log = next((log for log in mission.call_log if log['method'] == 'adjust_course' and 'x' in log['args']), None)
        assert compensation_log is not None

        assert compensation_log['args']['x'] == pytest.approx(6.0)
        assert compensation_log['args']['y'] == pytest.approx(0.0)


    def test_06_normal_conditions_returns_true(self, capsys):
        """Тест: нормальні умови -> нічого не викликається, повертає True"""
        strategy = WindReaction()
        mission = MockMission(max_wind=15.0) 
        reading = {'wind_speed': 10.0, 'wind_direction': 0}
        
        result = strategy.react(mission, reading)
        
        assert result is True
        assert len(mission.call_log) == 0