import pytest
from drones.bridge.air import AirPlatform
from drones.bridge.sea import SeaPlatform
from drones.bridge.surface import SurfacePlatform
from drones.bridge.controller import DroneController
from drones.config.mission_config import Coord


class TestAirPlatform:
    """Test air platform functionality"""
    
    def test_takeoff(self):
        """Test takeoff sequence"""
        platform = AirPlatform()
        assert platform.takeoff() == True
        assert platform.is_active == True
        assert platform.altitude > 0
    
    def test_land(self):
        """Test landing sequence"""
        platform = AirPlatform()
        platform.takeoff()
        assert platform.land() == True
        assert platform.is_active == False
        assert platform.altitude == 0
    
    def test_move_to(self):
        """Test movement"""
        platform = AirPlatform()
        platform.takeoff()
        
        target = Coord(100, 100, 50)
        assert platform.move_to(target) == True
        assert platform.current_position.x == target.x
        assert platform.current_position.y == target.y
    
    def test_adjust_course(self):
        """Test course adjustment"""
        platform = AirPlatform()
        platform.takeoff()
        
        original_pos = Coord(platform.current_position.x, platform.current_position.y, platform.current_position.z)
        platform.adjust_course({'x': 10, 'y': 5, 'z': 10})
        
        assert platform.current_position.x == original_pos.x + 10
        assert platform.current_position.y == original_pos.y + 5


class TestSeaPlatform:
    """Test sea platform functionality"""
    
    def test_submerge(self):
        """Test submerge sequence"""
        platform = SeaPlatform()
        assert platform.takeoff() == True
        assert platform.is_active == True
        assert platform.depth > 0
        assert platform.current_position.z < 0
    
    def test_surface(self):
        """Test surface sequence"""
        platform = SeaPlatform()
        platform.takeoff()
        assert platform.land() == True
        assert platform.is_active == False
        assert platform.depth == 0


class TestSurfacePlatform:
    """Test surface platform functionality"""
    
    def test_start_system(self):
        """Test starting ground system"""
        platform = SurfacePlatform()
        assert platform.takeoff() == True
        assert platform.is_active == True
    
    def test_move_ignores_z(self):
        """Test that ground movement ignores z coordinate"""
        platform = SurfacePlatform()
        platform.takeoff()
        
        target = Coord(50, 50, 100)
        platform.move_to(target)
        
        assert platform.current_position.x == target.x
        assert platform.current_position.y == target.y
        assert platform.current_position.z == platform.terrain_clearance


class TestDroneController:
    """Test drone controller (Bridge abstraction)"""
    
    def test_controller_with_air_platform(self):
        """Test controller delegates to air platform"""
        platform = AirPlatform()
        controller = DroneController(platform)
        
        assert controller.start() == True
        assert platform.is_active == True
    
    def test_goto_with_retries(self):
        """Test goto with retry logic"""
        platform = AirPlatform()
        controller = DroneController(platform)
        controller.start()
        
        target = Coord(100, 100, 50)
        assert controller.goto(target, retries=3) == True
    
    def test_swarm_mode(self):
        """Test swarm mode setting"""
        platform = AirPlatform()
        controller = DroneController(platform)
        
        controller.set_swarm()
        assert platform.mode == "swarm"
        
        controller.set_single()
        assert platform.mode == "single"
    
    def test_position_tracking(self):
        """Test position tracking"""
        platform = AirPlatform()
        controller = DroneController(platform)
        controller.start()
        
        target = Coord(50, 75, 100)
        controller.goto(target)
        
        position = controller.get_position()
        assert position.x == target.x
        assert position.y == target.y