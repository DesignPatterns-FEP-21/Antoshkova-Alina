"""
A simple example of system usage
"""
from drones.factory.mission_factory import MissionFactory
from drones.config.example_configs import get_example_config


def run_simple_example():
    """Run a simple mission"""
    print("=" * 60)
    print("DRONE SYSTEM EXAMPLE")
    print("=" * 60)
    
    factory = MissionFactory()
    mission_type = "SeaExploration"  
    
    print(f"\nStarting mission: {mission_type}")
    
    config = get_example_config(mission_type)
    
    print(f"   Mission Type: {config['mission_type']}")
    print(f"   Environment: {config['environment_type']}")
    print(f"   Platform: {config['platform_type']}")
    print(f"   Target: {config['target_area']}")
    
    input("\n   Press Enter to start the mission...")
    
    print("\nCreating mission...")
    mission = factory.create_from_dict(config)
    
    print("Executing mission...\n")
    result = mission.execute_mission()
    
    print("\n" + "=" * 60)
    print("MISSION RESULTS")
    print("=" * 60)
    print(f"Status: {result['status']}")
    print(f"Mission ID: {result['mission_id']}")
    print(f"Type: {result['mission_type']}")
    
    if 'data' in result and result['data']:
        print(f"\nData collected: {len(result['data'])} categories")
        for key in list(result['data'].keys())[:5]:  
            print(f"   - {key}")
    
    print("\nExample finished!")


if __name__ == "__main__":
    try:
        run_simple_example()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user.")
    except Exception as e:
        print(f"\n\nError: {e}")
        import traceback
        traceback.print_exc()