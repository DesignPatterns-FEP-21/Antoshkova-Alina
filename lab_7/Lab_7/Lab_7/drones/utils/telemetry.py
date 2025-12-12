"""Telemetry utilities for tracking drone metrics and performance"""
import time
from typing import Dict, Any, List
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class TelemetryData:
    """Telemetry data point"""
    timestamp: float
    position: Dict[str, float]
    battery_level: float
    status: str
    additional_data: Dict[str, Any] = field(default_factory=dict)


class TelemetryTracker:
    """Track and record telemetry data during missions"""
    
    def __init__(self, mission_id: str):
        self.mission_id = mission_id
        self.telemetry_log: List[TelemetryData] = []
        self.start_time = time.time()
        self.metrics = {
            "distance_traveled": 0.0,
            "max_altitude": 0.0,
            "min_altitude": 0.0,
            "battery_consumed": 0.0,
            "events_processed": 0,
            "warnings_issued": 0,
            "errors_encountered": 0
        }
    
    def record_telemetry(
        self,
        position: Dict[str, float],
        battery_level: float,
        status: str,
        **kwargs
    ):
        """Record a telemetry data point"""
        data = TelemetryData(
            timestamp=time.time(),
            position=position,
            battery_level=battery_level,
            status=status,
            additional_data=kwargs
        )
        self.telemetry_log.append(data)
        
        # Update metrics
        altitude = position.get('z', 0)
        if altitude > self.metrics['max_altitude']:
            self.metrics['max_altitude'] = altitude
        if altitude < self.metrics['min_altitude']:
            self.metrics['min_altitude'] = altitude
    
    def record_event(self, event_type: str):
        """Record an event occurrence"""
        self.metrics['events_processed'] += 1
    
    def record_warning(self, warning: str):
        """Record a warning"""
        self.metrics['warnings_issued'] += 1
        print(f"[TELEMETRY WARNING] {warning}")
    
    def record_error(self, error: str):
        """Record an error"""
        self.metrics['errors_encountered'] += 1
        print(f"[TELEMETRY ERROR] {error}")
    
    def update_distance(self, distance: float):
        """Update total distance traveled"""
        self.metrics['distance_traveled'] += distance
    
    def update_battery_consumed(self, amount: float):
        """Update battery consumption"""
        self.metrics['battery_consumed'] += amount
    
    def get_telemetry_summary(self) -> Dict[str, Any]:
        """Get summary of telemetry data"""
        duration = time.time() - self.start_time
        
        summary = {
            "mission_id": self.mission_id,
            "duration_seconds": round(duration, 2),
            "data_points": len(self.telemetry_log),
            "metrics": self.metrics.copy()
        }
        
        if self.telemetry_log:
            first = self.telemetry_log[0]
            last = self.telemetry_log[-1]
            
            summary['start_battery'] = first.battery_level
            summary['end_battery'] = last.battery_level
            summary['battery_used'] = round(first.battery_level - last.battery_level, 2)
            summary['start_position'] = first.position
            summary['end_position'] = last.position
        
        return summary
    
    def get_telemetry_log(self) -> List[Dict[str, Any]]:
        """Get full telemetry log"""
        return [
            {
                "timestamp": data.timestamp,
                "position": data.position,
                "battery_level": data.battery_level,
                "status": data.status,
                **data.additional_data
            }
            for data in self.telemetry_log
        ]
    
    def export_telemetry(self, filepath: str):
        """Export telemetry to JSON file"""
        import json
        
        export_data = {
            "summary": self.get_telemetry_summary(),
            "log": self.get_telemetry_log()
        }
        
        with open(filepath, 'w') as f:
            json.dump(export_data, f, indent=2)
        
        print(f"[TELEMETRY] Exported to {filepath}")
    
    def print_summary(self):
        """Print telemetry summary"""
        summary = self.get_telemetry_summary()
        
        print("\n" + "="*60)
        print("TELEMETRY SUMMARY")
        print("="*60)
        print(f"Mission ID: {summary['mission_id']}")
        print(f"Duration: {summary['duration_seconds']}s")
        print(f"Data Points: {summary['data_points']}")
        print(f"\nMetrics:")
        for key, value in summary['metrics'].items():
            print(f"  {key}: {value}")
        
        if 'battery_used' in summary:
            print(f"\nBattery:")
            print(f"  Start: {summary['start_battery']}%")
            print(f"  End: {summary['end_battery']}%")
            print(f"  Used: {summary['battery_used']}%")
        
        print("="*60 + "\n")