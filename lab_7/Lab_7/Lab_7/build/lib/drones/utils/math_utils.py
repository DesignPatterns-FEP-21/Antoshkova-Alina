"""Mathematical utilities for drone navigation and calculations"""
import math
from typing import Tuple
from ..config.mission_config import Coord


def calculate_distance_3d(pos1: Coord, pos2: Coord) -> float:
    """Calculate 3D Euclidean distance between two coordinates"""
    return math.sqrt(
        (pos2.x - pos1.x) ** 2 +
        (pos2.y - pos1.y) ** 2 +
        (pos2.z - pos1.z) ** 2
    )


def calculate_distance_2d(pos1: Coord, pos2: Coord) -> float:
    """Calculate 2D distance (ignoring z coordinate)"""
    return math.sqrt(
        (pos2.x - pos1.x) ** 2 +
        (pos2.y - pos1.y) ** 2
    )


def calculate_bearing(pos1: Coord, pos2: Coord) -> float:
    """Calculate bearing (angle) from pos1 to pos2 in degrees"""
    dx = pos2.x - pos1.x
    dy = pos2.y - pos1.y
    bearing = math.degrees(math.atan2(dy, dx))
    return (bearing + 360) % 360


def calculate_vector(start: Coord, end: Coord) -> Tuple[float, float, float]:
    """Calculate direction vector from start to end"""
    return (
        end.x - start.x,
        end.y - start.y,
        end.z - start.z
    )


def normalize_vector(vector: Tuple[float, float, float]) -> Tuple[float, float, float]:
    """Normalize a 3D vector to unit length"""
    magnitude = math.sqrt(vector[0]**2 + vector[1]**2 + vector[2]**2)
    if magnitude == 0:
        return (0, 0, 0)
    return (
        vector[0] / magnitude,
        vector[1] / magnitude,
        vector[2] / magnitude
    )


def wind_compensation_vector(wind_speed: float, wind_direction: float) -> Tuple[float, float]:
    """Calculate compensation vector for wind"""
    wind_rad = math.radians(wind_direction)
    return (
        -math.cos(wind_rad) * wind_speed * 0.3,
        -math.sin(wind_rad) * wind_speed * 0.3
    )


def current_compensation_vector(current_speed: float, current_direction: float) -> Tuple[float, float]:
    """Calculate compensation vector for water current"""
    current_rad = math.radians(current_direction)
    return (
        -math.cos(current_rad) * current_speed * 0.5,
        -math.sin(current_rad) * current_speed * 0.5
    )


def estimate_travel_time(distance: float, speed: float) -> float:
    """Estimate travel time in seconds"""
    if speed <= 0:
        return float('inf')
    return distance / speed


def calculate_fuel_consumption(distance: float, base_rate: float = 0.1) -> float:
    """Calculate estimated fuel/battery consumption"""
    return distance * base_rate