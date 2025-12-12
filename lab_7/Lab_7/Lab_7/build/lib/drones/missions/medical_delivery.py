from typing import Dict, Any, List
from ..template.base import DroneMission
import random


class MedicalDeliveryMission(DroneMission):
    def perform_payload_action(self):
        print("[STEP 6] Performing emergency medical delivery...")
        
        self._log("Starting emergency delivery protocol")
        
        cargo = self.config.behavior_params.get('cargo', {})
        print(f"   Cargo: {cargo.get('type', 'Medical supplies')}")
        print(f"   Weight: {cargo.get('weight', 2.5)} kg")
        print(f"   Temperature requirement: {cargo.get('temp_range', '2-8°C')}")
        
        print("   Verifying cargo integrity...")
        cargo_check = self._check_cargo_integrity(cargo)
        self.mission_data['cargo_check'] = cargo_check
        
        if not cargo_check['secure']:
            print("   WARNING: Cargo security issue detected")
            self._secure_cargo()
        
        print("   Monitoring cargo temperature...")
        temp_data = self._monitor_temperature(cargo)
        self.mission_data['temperature_log'] = temp_data
        print(f"   Temperature stable: {temp_data['current_temp']}°C")
        
        print("   Engaging high-speed emergency route...")
        route_data = self._navigate_emergency_route()
        self.mission_data['route'] = route_data
        print(f"   ETA: {route_data['eta']} minutes")
        
        print("   Approaching delivery site...")
        landing_data = self._precise_landing()
        self.mission_data['landing'] = landing_data
        
        if landing_data['success']:
            print(f"   Landed at coordinates: {landing_data['coordinates']}")
            
            print("   Releasing cargo...")
            delivery = self._deliver_cargo(cargo)
            self.mission_data['delivery'] = delivery
            print(f"   Cargo delivered successfully")
            print(f"   Received by: {delivery['recipient']}")
        else:
            print(f"   Landing failed: {landing_data['reason']}")
        
        self._log("Medical delivery completed")
    
    def collect_and_store_data(self):
        print("[STEP 8] Compiling delivery report...")
        
        delivery = self.mission_data.get('delivery', {})
        route = self.mission_data.get('route', {})
        
        report = {
            "delivery_status": "completed" if delivery.get('confirmed') else "failed",
            "flight_time": route.get('actual_time', 0),
            "distance_covered": route.get('distance', 0),
            "average_speed": route.get('avg_speed', 0),
            "cargo_condition": self._assess_cargo_condition(),
            "temperature_maintained": self._check_temp_compliance(),
            "recipient_confirmed": delivery.get('confirmed', False),
            "emergency_priority": "high"
        }
        
        if delivery.get('confirmed'):
            report['delivery_time'] = delivery.get('timestamp')
            report['recipient_id'] = delivery.get('recipient')
            report['signature'] = delivery.get('signature', 'Digital confirmation received')
        
        self.mission_data['delivery_report'] = report
        
        print(f"   Delivery status: {report['delivery_status'].upper()}")
        print(f"   Flight time: {report['flight_time']:.1f} minutes")
        print(f"   Distance: {report['distance_covered']:.2f} km")
        print(f"   Temperature maintained: {report['temperature_maintained']}")
        
        if report['recipient_confirmed']:
            print(f"   Recipient confirmed: {report['recipient_id']}")
        
        self._log("Delivery report compiled")
    
    def _check_cargo_integrity(self, cargo: Dict) -> Dict[str, Any]:
        return {
            "secure": random.choice([True, True, True, False]),
            "weight_verified": True,
            "seals_intact": random.choice([True, True, False]),
            "packaging_condition": random.choice(["excellent", "good", "fair"])
        }
    
    def _secure_cargo(self):
        print("   Securing cargo bay...")
        self._log("Cargo secured")
    
    def _monitor_temperature(self, cargo: Dict) -> Dict[str, Any]:
        target_temp = cargo.get('target_temp', 5.0)
        
        readings = []
        for i in range(5):
            temp = target_temp + random.uniform(-1, 1)
            readings.append({
                "time": i * 2,
                "temperature": round(temp, 1)
            })
        
        return {
            "readings": readings,
            "current_temp": readings[-1]['temperature'],
            "target_temp": target_temp,
            "within_range": True
        }
    
    def _navigate_emergency_route(self) -> Dict[str, Any]:
        distance = random.uniform(10, 50)
        speed = random.uniform(20, 30)
        time = (distance * 1000) / speed / 60
        
        return {
            "distance": round(distance, 2),
            "avg_speed": round(speed, 1),
            "eta": round(time, 1),
            "actual_time": round(time * random.uniform(0.9, 1.1), 1),
            "route_type": "direct",
            "obstacles_avoided": random.randint(0, 3)
        }
    
    def _precise_landing(self) -> Dict[str, Any]:
        success = random.choice([True, True, True, False])
        
        result = {
            "success": success,
            "coordinates": (
                self.config.target_area.x + random.uniform(-1, 1),
                self.config.target_area.y + random.uniform(-1, 1)
            ),
            "accuracy": random.uniform(0.1, 0.5),
            "attempts": 1 if success else random.randint(2, 3)
        }
        
        if not success:
            result['reason'] = random.choice([
                "High winds",
                "Obstacle detected",
                "Unstable ground",
                "GPS signal loss"
            ])
        
        return result
    
    def _deliver_cargo(self, cargo: Dict) -> Dict[str, Any]:
        return {
            "confirmed": True,
            "recipient": f"RESPONDER_{random.randint(100, 999)}",
            "timestamp": random.uniform(1000, 2000),
            "cargo_type": cargo.get('type', 'Medical supplies'),
            "signature": f"SIG_{random.randint(10000, 99999)}",
            "condition_on_delivery": "excellent"
        }
    
    def _assess_cargo_condition(self) -> str:
        conditions = ["excellent", "good", "fair"]
        weights = [70, 25, 5]
        return random.choices(conditions, weights=weights)[0]
    
    def _check_temp_compliance(self) -> bool:
        return random.choice([True, True, True, False])