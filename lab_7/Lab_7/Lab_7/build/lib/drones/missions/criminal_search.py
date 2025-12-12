from typing import Dict, Any, List
from ..template.base import DroneMission
import random


class CriminalSearchMission(DroneMission):
    def perform_payload_action(self):
        print("[STEP 6] Performing criminal search operations...")
        
        self._log("Starting search pattern")
        
        target_desc = self.config.behavior_params.get('target_description', {})
        print(f"   Target: {target_desc.get('description', 'Unknown suspect')}")
        
        print("   Patrolling search area...")
        patrol_data = self._patrol_area()
        self.mission_data['patrol'] = patrol_data
        print(f"   Area covered: {patrol_data['area_covered']} km²")
        
        print("   Thermal imaging scan...")
        thermal_contacts = self._thermal_scan()
        self.mission_data['thermal_contacts'] = thermal_contacts
        print(f"   Heat signatures detected: {len(thermal_contacts)}")
        
        if thermal_contacts:
            print("   Running facial recognition...")
            recognition_results = self._facial_recognition(thermal_contacts, target_desc)
            self.mission_data['recognition'] = recognition_results
            
            if recognition_results['matches']:
                print(f"   MATCH FOUND! Confidence: {recognition_results['best_match']['confidence']}")
                self._track_target(recognition_results['best_match'])
            else:
                print("   No positive match found")
        
        print("   Night vision sweep...")
        night_scan = self._night_vision_scan()
        self.mission_data['night_scan'] = night_scan
        print(f"   Subjects observed: {night_scan['subjects_detected']}")
        
        self._log("Search operations completed")
    
    def collect_and_store_data(self):
        print("[STEP 8] Compiling search report...")
        
        recognition = self.mission_data.get('recognition', {})
        matches = recognition.get('matches', [])
        
        report = {
            "search_duration": random.uniform(30, 120),
            "area_covered": random.uniform(5, 25),
            "persons_detected": len(self.mission_data.get('thermal_contacts', [])),
            "positive_matches": len(matches),
            "target_located": len(matches) > 0,
            "evidence_collected": self._collect_evidence(),
            "coordinates_transmitted": len(matches) > 0
        }
        
        if matches:
            best_match = recognition.get('best_match', {})
            report['target_location'] = best_match.get('location', 'Unknown')
            report['confidence_level'] = best_match.get('confidence', 0)
        
        self.mission_data['search_report'] = report
        
        print(f"   Search duration: {report['search_duration']:.1f} minutes")
        print(f"   Area covered: {report['area_covered']:.1f} km²")
        print(f"   Persons detected: {report['persons_detected']}")
        
        if report['target_located']:
            print(f"   TARGET LOCATED")
            print(f"   Location: {report['target_location']}")
            print(f"   Confidence: {report['confidence_level']:.1%}")
        else:
            print(f"   Target not located")
        
        self._log("Search report compiled")
    
    def _patrol_area(self) -> Dict[str, Any]:
        return {
            "area_covered": random.uniform(5, 25),
            "pattern": random.choice(["spiral", "grid", "perimeter", "random"]),
            "altitude": random.uniform(50, 150),
            "speed": random.uniform(10, 25)
        }
    
    def _thermal_scan(self) -> List[Dict[str, Any]]:
        contacts = []
        num_contacts = random.randint(0, 10)
        
        for i in range(num_contacts):
            contacts.append({
                "contact_id": f"THERMAL_{i+1:02d}",
                "location": (
                    random.uniform(0, 1000),
                    random.uniform(0, 1000)
                ),
                "temperature": random.uniform(35, 37),
                "size": random.choice(["human", "animal", "vehicle"]),
                "movement": random.choice(["stationary", "walking", "running", "vehicle"])
            })
        
        return contacts
    
    def _facial_recognition(self, contacts: List, target_desc: Dict) -> Dict[str, Any]:
        matches = []
        
        for contact in contacts:
            if contact['size'] == 'human':
                confidence = random.uniform(0.3, 0.95)
                
                match_threshold = 0.85 if len(contacts) < 5 else 0.90
                
                if confidence > match_threshold:
                    matches.append({
                        "contact_id": contact['contact_id'],
                        "confidence": confidence,
                        "location": contact['location'],
                        "timestamp": random.uniform(1000, 2000)
                    })
        
        result = {
            "matches": matches,
            "total_scanned": len([c for c in contacts if c['size'] == 'human']),
            "algorithm": "FaceNet_v3"
        }
        
        if matches:
            result['best_match'] = max(matches, key=lambda x: x['confidence'])
        
        return result
    
    def _track_target(self, target: Dict):
        print(f"   Tracking target at {target['location']}")
        print(f"   Transmitting coordinates to law enforcement")
        print(f"   Activating spotlight")
        print(f"   Broadcasting audio warning")
        
        self._log(f"Target tracked: {target['contact_id']}")
    
    def _night_vision_scan(self) -> Dict[str, Any]:
        return {
            "subjects_detected": random.randint(0, 8),
            "visibility": random.choice(["excellent", "good", "fair", "poor"]),
            "suspicious_activity": random.choice([True, False]),
            "vehicles_detected": random.randint(0, 5)
        }
    
    def _collect_evidence(self) -> List[str]:
        evidence = []
        
        possible_evidence = [
            "High-resolution photographs",
            "Thermal imaging footage",
            "GPS coordinate logs",
            "Facial recognition matches",
            "Movement pattern analysis",
            "Vehicle identification"
        ]
        
        return random.sample(possible_evidence, k=random.randint(2, 4))