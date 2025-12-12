from __future__ import annotations
import json
from container import create_container
from ship import Ship, ShipCapacity
from port import Port


class Main:
    """
    Main application class for simulating ships, ports, and containers.

    This class is responsible for:
    - Loading input data from a JSON file.
    - Initializing ports, ships, and containers.
    - Performing actions (load, unload, sail, refuel).
    - Producing a JSON output with the final state of ports and ships.
    """

    def __init__(self):
        """Initialize empty dictionaries for ports, containers, ships, and input data."""
        self.ports = {}
        self.containers = {}
        self.ships = {}
        self.data = {}
        
    def load_data(self):
        """
        Load simulation data from the 'input.json' file.

        Reads ports, containers, ships, and actions into self.data.
        """
        with open("input.json", "r", encoding="utf-8") as f:
            self.data = json.load(f)
            
    def output(self):
        """
        Write the final simulation results to 'output.json'.

        Uses the result() method to generate a structured dictionary and 
        saves it as a formatted JSON file.
        """
        with open("output.json", "w", encoding="utf-8") as f:
            json.dump(self.result(), f, indent=4)
            
    def result(self) -> dict:
        """
        Collect the detailed current state of ports and ships.

        Returns:
            dict: A dictionary containing:
                - Ports with detailed container info and docked ships.
                - Ships with fuel, detailed container info, current port,
                and capacity limits.
        """
        res = {
            "ports": {
                p_id: {
                    "containers": [
                        {
                            "id": c.ID,
                            "weight": c.weight,
                            "type": c.get_container_type()
                        } for c in port.containers
                    ],
                    "ships": [
                        ship.ID for ship in self.ships.values() if ship.current_port.ID == p_id
                    ]
                } for p_id, port in self.ports.items()
            },
            "ships": {
                s_id: {
                    "fuel": ship.fuel,
                    "current_port": ship.current_port.ID,
                    "containers": [
                        {
                            "id": c.ID,
                            "weight": c.weight,
                            "type": c.get_container_type(),
                            "consumption": c.consumption()
                        } for c in ship.containers
                    ],
                    "capacity": {
                        "total_weight": ship.capacity.total_weight_capacity,
                        "max_all": ship.capacity.max_nuber_of_all_containers,
                        "max_heavy": ship.capacity.max_number_of_heavy_containers,
                        "max_refrigerated": ship.capacity.max_number_of_refrigerated_containers,
                        "max_liquid": ship.capacity.max_number_of_liquid_containers,
                        "current_weight": ship.capacity.current_weight
                    }
                } for s_id, ship in self.ships.items()
            }
        }
        return res

    def perform_actions(self):
        """
        Execute all actions defined in the input data.
        
        If a 'sail' action fails, the simulation of the trip is aborted.
        
        Supported actions:
            - 'load': Load a container onto a ship.
            - 'unload': Unload a container from a ship.
            - 'sail': Move a ship to a new port.
            - 'refuel': Add fuel to a ship.
        """
        for act in self.data["actions"]:
            if act["action"] == "load":
                ship = self.ships[act["ship"]]
                cont = self.containers[act["container"]]
                ship.load(cont)
                
            elif act["action"] == "unload":
                ship = self.ships[act["ship"]]
                cont = self.containers[act["container"]]
                ship.unload(cont.ID)
                
            elif act["action"] == "sail":
                ship = self.ships[act["ship"]]
                dest = self.ports[act["destination"]]
                if not ship.sail_to(dest):
                    print(f"ship failed to go to another port")
                    break 
                
            elif act["action"] == "refuel":
                ship = self.ships[act["ship"]]
                ship.re_fuel(act["amount"])
    
    def create_containers(self):
        self.containers = {c["id"]: create_container(c) for c in self.data["containers"]}
        initial_port_id = self.data["ships"][0]["port"]
        port1: Port = self.ports[initial_port_id]

        for c_id in self.containers:
            port1.containers.append(self.containers[c_id])
            print(f"to port {port1.ID} appended cont: {c_id}   now {len(port1.containers)} containers")
            
    def create_ships(self):
        for s in self.data["ships"]:
            capacity = ShipCapacity(
                s["capacity"]["total_weight"],
                s["capacity"]["max_all"],
                s["capacity"]["max_heavy"],
                s["capacity"]["max_refrigerated"],
                s["capacity"]["max_liquid"],
            )
            self.ships[s["id"]] = Ship(
                s["id"], s["fuel"], self.ports[s["port"]], s["fuel_consumption"], capacity
            )
           
    def create_ports(self):
         for p in self.data['ports']:
            self.ports[p["id"]] = Port(p["id"], p["latitude"], p["longitude"])
            
    def setup(self):
        """
        Initialize ports, containers, and ships based on input data.

        - Creates Port objects for all ports.
        - Creates container objects via create_container().
        - Creates Ship objects with capacity and initial state.
        - Places all containers in the initial port (Port 1).
        """
        self.load_data()
        self.create_ports()  
        self.create_containers()
        self.create_ships()  
            
    def run(self):
        """
        Run the main simulation.

        - Performs all actions from input.
        - Writes the final results to output.json.
        """
        self.perform_actions()
        self.output()


if __name__ == "__main__":
    app = Main()
    app.setup()
    app.run()