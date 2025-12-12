from dataclasses import dataclass, field
from typing import Dict, Any


@dataclass
class Coord:
    x: float
    y: float
    z: float = 0.0
    
    def __str__(self):
        return f"({self.x:.2f}, {self.y:.2f}, {self.z:.2f})"


@dataclass
class MissionConfig:
    mission_id: str
    mission_type: str
    environment_type: str
    platform_type: str
    mode: str
    target_area: Coord
    base_area: Coord
    thresholds: Dict[str, float] = field(default_factory=dict)
    behavior_params: Dict[str, Any] = field(default_factory=dict)
    
    def __post_init__(self):
        default_thresholds = {
            "max_wind_speed": 15.0,
            "max_wave_height": 3.0,
            "min_visibility": 100.0,
            "max_terrain_roughness": 5.0,
            "battery_critical": 20.0,
        }
        for key, value in default_thresholds.items():
            if key not in self.thresholds:
                self.thresholds[key] = value