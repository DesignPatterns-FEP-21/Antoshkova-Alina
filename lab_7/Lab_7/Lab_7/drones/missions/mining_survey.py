from typing import Dict, Any, List
from ..template.base import DroneMission
import random


class MiningSurveyMission(DroneMission):
    def perform_payload_action(self):
        print("[STEP 6] Performing underground mine survey...")
        
        self._log("Starting tunnel inspection protocol")
        
        print("   Activating LiDAR scan for tunnel mapping...")
        lidar_data = self._perform_lidar_scan()
        self.mission_data['lidar_map'] = lidar_data
        print(f"   Scanned length: {lidar_data['length_scanned']}m")
        
        print("   Analyzing air quality for hazardous gases...")
        gas_data = self._analyze_air_quality()
        self.mission_data['gas_analysis'] = gas_data
        print(f"   Methane level: {gas_data['methane_ppm']} ppm")
        
        print("   Checking structural integrity for collapses...")
        collapse_check = self._detect_collapse_risk()
        self.mission_data['collapse_risk'] = collapse_check
        
        if collapse_check['risk_detected']:
            print("   WARNING: Structural instability detected! Rerouting.")
            self._stabilize_temporary_support()
        
        print("   Collecting geological data...")
        geo_samples = self._collect_geo_data()
        self.mission_data['geo_data'] = geo_samples
        
        self._log("Mine survey completed")
    
    def collect_and_store_data(self):
        print("[STEP 8] Compiling geological and safety report...")
        
        gas_data = self.mission_data.get('gas_analysis', {})
        collapse_risk = self.mission_data.get('collapse_risk', {})
        
        report = {
            "survey_duration_min": random.uniform(45, 150),
            "tunnels_mapped_m": self.mission_data.get('lidar_map', {}).get('length_scanned', 0),
            "gas_hazard_level": self._assess_gas_hazard(gas_data),
            "structural_stability": collapse_risk.get('overall_risk', 'stable'),
            "collapse_points": len(collapse_risk.get('risk_locations', [])),
            "geological_findings": self._summarize_geology()
        }
        
        self.mission_data['survey_report'] = report
        
        print(f"   Structural Risk: {report['structural_stability'].upper()}")
        print(f"   Gas Hazard: {report['gas_hazard_level'].upper()}")
        print(f"   Collapse points: {report['collapse_points']}")
        
        self._log("Survey report compiled")
    
    def _perform_lidar_scan(self) -> Dict[str, Any]:
        return {
            "length_scanned": random.uniform(500, 2000),
            "point_density": "high",
            "accuracy_cm": random.uniform(1, 5)
        }
    
    def _analyze_air_quality(self) -> Dict[str, Any]:
        return {
            "methane_ppm": random.uniform(0, 500),
            "co2_ppm": random.uniform(800, 5000),
            "o2_perc": random.uniform(19, 21),
            "temp_c": random.uniform(25, 35)
        }
    
    def _detect_collapse_risk(self) -> Dict[str, Any]:
        risk = random.choice([True, False, False, False])
        locations = []
        if risk:
            for i in range(random.randint(1, 3)):
                locations.append((random.uniform(100, 1000), random.uniform(100, 1000)))
        
        return {
            "risk_detected": risk,
            "risk_locations": locations,
            "overall_risk": "critical" if risk else "stable"
        }
    
    def _stabilize_temporary_support(self):
        print("   Activating temporary support mechanism...")
        self._log("Temporary stabilization deployed")

    def _collect_geo_data(self) -> List[Dict]:
        return [{
            "rock_type": random.choice(["slate", "granite", "coal"]),
            "depth_m": random.uniform(50, 200)
        }]
    
    def _assess_gas_hazard(self, gas_data: Dict) -> str:
        if gas_data.get('methane_ppm', 0) > 100 or gas_data.get('co2_ppm', 0) > 2000:
            return "High"
        elif gas_data.get('methane_ppm', 0) > 20:
            return "Medium"
        else:
            return "Low"
    
    def _summarize_geology(self) -> List[str]:
        return random.sample(["High presence of coal seams", "Stable rock formation", "Water seepage detected"], k=random.randint(1, 2))