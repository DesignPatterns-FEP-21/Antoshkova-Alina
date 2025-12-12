from typing import Dict, Any, List
from ..template.base import DroneMission
import random


class FirePatrolMission(DroneMission):
    def perform_payload_action(self):
        print("[STEP 6] Performing fire patrol and hazard assessment...")
        
        self._log("Starting thermal scan for fire sources")
        
        target_zone = self.config.target_area
        print(f"   Patrolling forest area around: ({target_zone.x}, {target_zone.y})")
        
        print("   Thermal imaging scan for hotspots...")
        hotspots = self._thermal_scan_hotspots()
        self.mission_data['hotspots'] = hotspots
        print(f"   Fire hotspots detected: {len(hotspots)}")
        
        if hotspots:
            print("   Analyzing fire intensity and spread rate...")
            fire_analysis = self._analyze_fire_spread(hotspots)
            self.mission_data['fire_analysis'] = fire_analysis
            print(f"   Highest temperature: {fire_analysis['max_temp']}°C")
            print(f"   Spread rate: {fire_analysis['spread_rate']} m/min")
            
            if fire_analysis['is_critical']:
                print("   WARNING: CRITICAL fire situation. Transmitting real-time coordinates.")
                self.controller.broadcast("CRITICAL_FIRE_ALERT")
        else:
            print("   No significant fire activity detected.")
        
        print("   Checking for smoke and environmental impact...")
        smoke_data = self._sample_smoke_levels()
        self.mission_data['smoke_levels'] = smoke_data
        
        self._log("Fire patrol operations completed")
    
    def collect_and_store_data(self):
        print("[STEP 8] Compiling fire assessment report...")
        
        hotspots = self.mission_data.get('hotspots', [])
        analysis = self.mission_data.get('fire_analysis', {})
        
        report = {
            "patrol_duration": random.uniform(30, 90),
            "area_inspected_sq_km": random.uniform(10, 50),
            "active_hotspots": len(hotspots),
            "fire_status": analysis.get('status', 'NONE'),
            "predicted_spread_rate_m_min": analysis.get('spread_rate', 0),
            "highest_temperature_c": analysis.get('max_temp', 0),
            "action_recommended": "Containment" if len(hotspots) > 0 else "Monitoring"
        }
        
        self.mission_data['fire_report'] = report
        
        print(f"   Fire Status: {report['fire_status']}")
        print(f"   Hotspots: {report['active_hotspots']}")
        print(f"   Recommended: {report['action_recommended']}")
        
        self._log("Fire assessment report compiled")
    
   
    def _thermal_scan_hotspots(self) -> List[Dict[str, Any]]:
        contacts = []
        num_hotspots = random.randint(0, 5)
        
        for i in range(num_hotspots):
            contacts.append({
                "hotspot_id": f"FIRE_{i+1:02d}",
                "location": (random.uniform(0, 2000), random.uniform(0, 2000)),
                "temperature": random.uniform(80, 500),
                "size_m2": random.uniform(1, 10),
            })
        
        return contacts
    
    def _analyze_fire_spread(self, hotspots: List) -> Dict[str, Any]:
        max_temp = max(h['temperature'] for h in hotspots) if hotspots else 0
        spread_rate = random.uniform(0.5, 5.0)
        
        return {
            "max_temp": round(max_temp, 1),
            "spread_rate": round(spread_rate, 1),
            "status": "ACTIVE_CONTAINABLE" if max_temp < 300 else "ACTIVE_CRITICAL",
            "is_critical": max_temp > 400 or spread_rate > 3.0
        }

    def _sample_smoke_levels(self) -> Dict[str, Any]:
        return {
            "co2_ppm": random.uniform(400, 1000),
            "visibility_reduction": random.uniform(0.1, 0.5),
            "particulate_matter": random.uniform(50, 200)
        }