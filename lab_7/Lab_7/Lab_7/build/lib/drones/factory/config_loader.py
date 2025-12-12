import json
from typing import Dict, Any


class ConfigLoader:
    """Utility for loading mission configurations"""
    
    @staticmethod
    def load_from_json(filepath: str) -> Dict[str, Any]:
        """Load configuration from JSON file"""
        with open(filepath, 'r') as f:
            return json.load(f)
    
    @staticmethod
    def validate_config(config: Dict[str, Any]) -> bool:
        """Validate configuration has required fields"""
        required_fields = [
            'mission_id',
            'mission_type',
            'environment_type',
            'platform_type',
            'mode',
            'target_area',
            'base_area'
        ]
        
        for field in required_fields:
            if field not in config:
                raise ValueError(f"Missing required field: {field}")
        
        for coord_field in ['target_area', 'base_area']:
            coord = config[coord_field]
            if not all(k in coord for k in ['x', 'y']):
                raise ValueError(f"Invalid coordinates in {coord_field}")
        
        return True
    
    @staticmethod
    def get_example_config(mission_type: str) -> Dict[str, Any]:
        """Get example configuration for a mission type"""
        examples = {
            "SeaExploration": {
                "mission_id": "SEA_001",
                "mission_type": "SeaExploration",
                "environment_type": "sea",
                "platform_type": "sea",
                "mode": "single",
                "target_area": {"x": 500.0, "y": 500.0, "z": -50.0},
                "base_area": {"x": 0.0, "y": 0.0, "z": 0.0},
                "thresholds": {"max_wave_height": 3.0},
                "behavior_params": {}
            },
            "Agriculture": {
                "mission_id": "AGR_001",
                "mission_type": "Agriculture",
                "environment_type": "air",
                "platform_type": "air",
                "mode": "single",
                "target_area": {"x": 1000.0, "y": 1000.0, "z": 30.0},
                "base_area": {"x": 0.0, "y": 0.0, "z": 0.0},
                "thresholds": {"max_wind_speed": 15.0},
                "behavior_params": {"field_size": 50}
            },
            "DefectsDetection": {
                "mission_id": "DEF_001",
                "mission_type": "DefectsDetection",
                "environment_type": "air",
                "platform_type": "air",
                "mode": "single",
                "target_area": {"x": 200.0, "y": 50.0, "z": 25.0},
                "base_area": {"x": 0.0, "y": 0.0, "z": 0.0},
                "thresholds": {},
                "behavior_params": {"structure_type": "bridge"}
            },
            "CriminalSearch": {
                "mission_id": "CRIM_001",
                "mission_type": "CriminalSearch",
                "environment_type": "air",
                "platform_type": "air",
                "mode": "swarm",
                "target_area": {"x": 2000.0, "y": 2000.0, "z": 100.0},
                "base_area": {"x": 0.0, "y": 0.0, "z": 0.0},
                "thresholds": {},
                "behavior_params": {
                    "target_description": {"description": "Male, 180cm, dark jacket"}
                }
            },
            "MedicalDelivery": {
                "mission_id": "MED_001",
                "mission_type": "MedicalDelivery",
                "environment_type": "air",
                "platform_type": "air",
                "mode": "single",
                "target_area": {"x": 5000.0, "y": 3000.0, "z": 0.0},
                "base_area": {"x": 0.0, "y": 0.0, "z": 0.0},
                "thresholds": {},
                "behavior_params": {
                    "cargo": {
                        "type": "Insulin",
                        "weight": 2.5,
                        "temp_range": "2-8°C",
                        "target_temp": 5.0
                    }
                }
            }
        }
        
        return examples.get(mission_type, examples["SeaExploration"])