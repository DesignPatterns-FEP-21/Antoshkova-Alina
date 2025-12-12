from typing import Dict, Any
from ..template.base import DroneMission
import random


class SeaExplorationMission(DroneMission):
    def perform_payload_action(self):
        print("[STEP 6] Performing sea exploration...")
        
        self._log("Starting underwater exploration")
        
        target_depth = abs(self.config.target_area.z)
        print(f"   Diving to target depth: {target_depth}m")
        self._log(f"Reached depth: {target_depth}m")
        
        print("   Activating sonar scan...")
        sonar_data = self._perform_sonar_scan()
        self.mission_data['sonar_scan'] = sonar_data
        print(f"   Sonar detected {sonar_data['objects_detected']} underwater objects")
        
        print("   Collecting water samples...")
        samples = self._collect_water_samples()
        self.mission_data['water_samples'] = samples
        print(f"   Collected {len(samples)} water samples")
        
        print("   Taking underwater photographs...")
        photos = self._capture_underwater_photos()
        self.mission_data['photos'] = photos
        print(f"   Captured {photos['count']} photos")
        
        self._log("Sea exploration completed")
    
    def collect_and_store_data(self):
        print("[STEP 8] Collecting and storing exploration data...")
        
        findings = {
            "total_area_covered": random.uniform(50, 100),
            "marine_life_detected": random.randint(10, 50),
            "geological_features": random.randint(3, 10),
            "water_quality": self._analyze_water_quality(),
            "notable_discoveries": self._generate_discoveries()
        }
        
        self.mission_data['findings'] = findings
        print(f"   Total area covered: {findings['total_area_covered']:.2f} m²")
        print(f"   Marine life detected: {findings['marine_life_detected']} species")
        print(f"   Notable discoveries: {len(findings['notable_discoveries'])}")
        
        self._log("Data collected and stored")
    
    def _perform_sonar_scan(self) -> Dict[str, Any]:
        return {
            "objects_detected": random.randint(5, 20),
            "seafloor_depth": random.uniform(10, 200),
            "terrain_type": random.choice(["rocky", "sandy", "coral", "muddy"]),
            "scan_quality": random.uniform(0.7, 1.0)
        }
    
    def _collect_water_samples(self) -> list:
        samples = []
        for i in range(random.randint(3, 8)):
            samples.append({
                "sample_id": f"WATER_{i+1}",
                "depth": random.uniform(5, 50),
                "temperature": random.uniform(10, 20),
                "salinity": random.uniform(30, 40)
            })
        return samples
    
    def _capture_underwater_photos(self) -> Dict[str, Any]:
        return {
            "count": random.randint(50, 150),
            "resolution": "4K",
            "subjects": random.sample(
                ["coral", "fish", "rocks", "plants", "shipwreck", "cave"],
                k=random.randint(2, 4)
            )
        }
    
    def _analyze_water_quality(self) -> str:
        quality_scores = random.uniform(0, 1)
        if quality_scores > 0.8:
            return "Excellent"
        elif quality_scores > 0.6:
            return "Good"
        elif quality_scores > 0.4:
            return "Fair"
        else:
            return "Poor"
    
    def _generate_discoveries(self) -> list:
        possible_discoveries = [
            "Uncharted coral reef formation",
            "School of rare fish species",
            "Ancient shipwreck debris",
            "Underwater cave system",
            "Volcanic rock formation",
            "Kelp forest ecosystem"
        ]
        return random.sample(possible_discoveries, k=random.randint(1, 3))