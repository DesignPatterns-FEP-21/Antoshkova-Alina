from typing import Dict, Any, List
from ..template.base import DroneMission
import random


class DefectsDetectionMission(DroneMission):
    def perform_payload_action(self):
        print("[STEP 6] Performing infrastructure inspection...")
        
        self._log("Starting structure inspection")
        
        structure_type = self.config.behavior_params.get('structure_type', 'bridge')
        print(f"   Inspecting {structure_type}...")
        
        print("   Capturing high-resolution images...")
        images = self._capture_inspection_images(structure_type)
        self.mission_data['images'] = images
        print(f"   Captured {images['count']} images")
        
        print("   Analyzing for cracks and defects...")
        defects = self._detect_defects(images)
        self.mission_data['defects'] = defects
        print(f"   Detected {len(defects)} defects")
        
        print("   Performing thermal imaging...")
        thermal_data = self._thermal_analysis()
        self.mission_data['thermal'] = thermal_data
        print(f"   Hot spots detected: {thermal_data['anomalies']}")
        
        print("   Creating 3D structural map...")
        map_3d = self._create_3d_map(structure_type)
        self.mission_data['3d_map'] = map_3d
        print(f"   3D map created: {map_3d['point_cloud_size']} points")
        
        self._log("Inspection completed")
    
    def collect_and_store_data(self):
        print("[STEP 8] Compiling inspection report...")
        
        defects = self.mission_data.get('defects', [])
        
        critical = [d for d in defects if d['severity'] == 'critical']
        high = [d for d in defects if d['severity'] == 'high']
        medium = [d for d in defects if d['severity'] == 'medium']
        low = [d for d in defects if d['severity'] == 'low']
        
        report = {
            "structure_condition": self._assess_overall_condition(defects),
            "total_defects": len(defects),
            "critical_issues": len(critical),
            "high_priority": len(high),
            "medium_priority": len(medium),
            "low_priority": len(low),
            "recommended_actions": self._generate_recommendations(defects),
            "next_inspection": self._calculate_next_inspection(defects)
        }
        
        self.mission_data['inspection_report'] = report
        
        print(f"   Structure condition: {report['structure_condition']}")
        print(f"   Critical issues: {report['critical_issues']}")
        print(f"   High priority: {report['high_priority']}")
        print(f"   Medium priority: {report['medium_priority']}")
        print(f"   Low priority: {report['low_priority']}")
        print(f"   Next inspection: {report['next_inspection']}")
        
        self._log("Inspection report compiled")
    
    def _capture_inspection_images(self, structure_type: str) -> Dict[str, Any]:
        return {
            "count": random.randint(200, 500),
            "resolution": "12MP",
            "structure_type": structure_type,
            "coverage": random.uniform(95, 100)
        }
    
    def _detect_defects(self, images: Dict) -> List[Dict[str, Any]]:
        defects = []
        num_defects = random.randint(5, 25)
        
        defect_types = ["crack", "corrosion", "spalling", "deformation", "water_damage", "missing_component"]
        severities = ["low", "medium", "high", "critical"]
        
        for i in range(num_defects):
            defect = {
                "defect_id": f"DEF_{i+1:03d}",
                "type": random.choice(defect_types),
                "severity": random.choices(
                    severities,
                    weights=[40, 30, 20, 10]
                )[0],
                "location": {
                    "x": random.uniform(0, 100),
                    "y": random.uniform(0, 100),
                    "z": random.uniform(0, 50)
                },
                "size": random.uniform(0.1, 2.0),
                "confidence": random.uniform(0.8, 1.0)
            }
            defects.append(defect)
        
        return defects
    
    def _thermal_analysis(self) -> Dict[str, Any]:
        return {
            "anomalies": random.randint(0, 10),
            "temperature_range": (random.uniform(15, 20), random.uniform(25, 40)),
            "hot_spots": random.randint(0, 5),
            "cold_spots": random.randint(0, 3)
        }
    
    def _create_3d_map(self, structure_type: str) -> Dict[str, Any]:
        return {
            "point_cloud_size": random.randint(100000, 1000000),
            "accuracy": random.uniform(0.01, 0.05),
            "format": "PLY",
            "structure_type": structure_type
        }
    
    def _assess_overall_condition(self, defects: List) -> str:
        if not defects:
            return "Excellent"
        
        critical_count = sum(1 for d in defects if d['severity'] == 'critical')
        high_count = sum(1 for d in defects if d['severity'] == 'high')
        
        if critical_count > 0:
            return "Critical"
        elif high_count > 3:
            return "Poor"
        elif high_count > 0:
            return "Fair"
        else:
            return "Good"
    
    def _generate_recommendations(self, defects: List) -> List[str]:
        recommendations = []
        
        critical = [d for d in defects if d['severity'] == 'critical']
        if critical:
            recommendations.append("URGENT: Immediate repair required for critical defects")
        
        high = [d for d in defects if d['severity'] == 'high']
        if high:
            recommendations.append(f"Schedule repairs for {len(high)} high-priority defects within 30 days")
        
        cracks = [d for d in defects if d['type'] == 'crack']
        if len(cracks) > 5:
            recommendations.append("Monitor crack progression with follow-up inspection")
        
        corrosion = [d for d in defects if d['type'] == 'corrosion']
        if corrosion:
            recommendations.append("Apply anti-corrosion treatment to affected areas")
        
        return recommendations if recommendations else ["No immediate action required"]
    
    def _calculate_next_inspection(self, defects: List) -> str:
        critical = any(d['severity'] == 'critical' for d in defects)
        high = any(d['severity'] == 'high' for d in defects)
        
        if critical:
            return "1 month"
        elif high:
            return "3 months"
        elif len(defects) > 10:
            return "6 months"
        else:
            return "1 year"