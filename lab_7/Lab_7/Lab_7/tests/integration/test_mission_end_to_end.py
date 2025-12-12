import pytest
from drones.factory.mission_factory import MissionFactory
from drones.factory.config_loader import ConfigLoader

class TestEndToEndMissions:
    """Integration tests for complete mission execution"""
    
    def setup_method(self):
        """Setup for each test"""
        self.factory = MissionFactory()
    
    def test_sea_exploration_mission_complete(self):
        """Test complete sea exploration mission"""
        config = ConfigLoader.get_example_config("SeaExploration")
        mission = self.factory.create_from_dict(config)
        
        result = mission.execute_mission()
        
        assert result['status'] in ['COMPLETED', 'ABORTED']
        assert 'mission_id' in result
        assert 'data' in result
        assert 'drone_info' in result
        
        drone_info = result['drone_info']
        assert 'battery_level' in drone_info
        assert 'drone_type' in drone_info
        
        if result['status'] == 'COMPLETED':
            data = result['data']
            assert 'sonar_scan' in data
            assert 'water_samples' in data
            assert 'photos' in data
    
    def test_agriculture_mission_complete(self):
        """Test complete agriculture mission"""
        config = ConfigLoader.get_example_config("Agriculture")
        mission = self.factory.create_from_dict(config)
        
        result = mission.execute_mission()
        
        assert result['status'] in ['COMPLETED', 'ABORTED']
        
        if result['status'] == 'COMPLETED':
            data = result['data']
            assert 'grid_scan' in data
            assert 'crop_analysis' in data
            assert 'field_report' in data
    
    def test_defects_detection_mission_complete(self):
        """Test complete defects detection mission"""
        config = ConfigLoader.get_example_config("DefectsDetection")
        mission = self.factory.create_from_dict(config)
        
        result = mission.execute_mission()
        
        assert result['status'] in ['COMPLETED', 'ABORTED']
        
        if result['status'] == 'COMPLETED':
            data = result['data']
            assert 'images' in data
            assert 'defects' in data
            assert 'inspection_report' in data
    
    def test_criminal_search_mission_complete(self):
        """Test complete criminal search mission"""
        config = ConfigLoader.get_example_config("CriminalSearch")
        mission = self.factory.create_from_dict(config)
        
        result = mission.execute_mission()
        
        assert result['status'] in ['COMPLETED', 'ABORTED']
        
        if result['status'] == 'COMPLETED':
            data = result['data']
            assert 'patrol' in data
            assert 'thermal_contacts' in data
            assert 'search_report' in data
    
    def test_medical_delivery_mission_complete(self):
        """Test complete medical delivery mission"""
        config = ConfigLoader.get_example_config("MedicalDelivery")
        mission = self.factory.create_from_dict(config)
        
        result = mission.execute_mission()
        
        assert result['status'] in ['COMPLETED', 'ABORTED']
        
        if result['status'] == 'COMPLETED':
            data = result['data']
            assert 'cargo_check' in data
            assert 'temperature_log' in data
            assert 'delivery_report' in data
    
    def test_mission_with_custom_config(self):
        """Test mission with custom configuration"""
        config = {
            "mission_id": "CUSTOM_001",
            "mission_type": "SeaExploration",
            "environment_type": "sea",
            "platform_type": "sea",
            "mode": "single",
            "target_area": {"x": 200.0, "y": 200.0, "z": -30.0},
            "base_area": {"x": 0.0, "y": 0.0, "z": 0.0},
            "thresholds": {"max_wave_height": 2.5},
            "behavior_params": {}
        }
        
        mission = self.factory.create_from_dict(config)
        result = mission.execute_mission()
        
        assert result['mission_id'] == "CUSTOM_001"
        assert result['status'] in ['COMPLETED', 'ABORTED']
    
    def test_all_missions_have_unique_drones(self):
        """Test that each mission type creates appropriate drone"""
        mission_types = ["SeaExploration", "Agriculture", "DefectsDetection", 
                         "CriminalSearch", "MedicalDelivery"]
        
        drone_types = set()
        
        for mission_type in mission_types:
            config = ConfigLoader.get_example_config(mission_type)
            mission = self.factory.create_from_dict(config)
            
            drone_type = mission.controller.implementor.drone_type
            drone_types.add(drone_type)
            
            assert mission_type in drone_type
            
        assert len(drone_types) == 5
    
    def test_swarm_mode_configuration(self):
        """Test swarm mode can be configured"""
        config = ConfigLoader.get_example_config("CriminalSearch")
        config['mode'] = 'swarm'
        
        mission = self.factory.create_from_dict(config)
        
        assert mission.config.mode == 'swarm'
        assert mission.controller.implementor.mode == 'swarm'