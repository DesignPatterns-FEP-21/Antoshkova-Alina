from __future__ import annotations
import abc
from typing import TYPE_CHECKING, List

from container import Container, HeavyContainer, RefrigeratedContainer, LiquidContainer

if TYPE_CHECKING:
    from port import Port


class IShip(abc.ABC):
    """
    Interface for Ship objects.

    Defines the required methods for any ship implementation:
    - sail_to
    - re_fuel
    - load
    - unload
    """

    @abc.abstractmethod
    def sail_to(p: Port) -> bool:
        """
        Move the ship to another port.

        Args:
            p (Port): The destination port.

        Returns:
            bool: True if the ship successfully sailed, False otherwise.
        """
        pass
    
    @abc.abstractmethod
    def re_fuel(new_fuel: float):
        """
        Add fuel to the ship.

        Args:
            new_fuel (float): The amount of fuel to add.
        """
        pass
    
    @abc.abstractmethod
    def load(cont: Container) -> bool:
        """
        Load a container onto the ship.

        Args:
            cont (Container): The container to load.

        Returns:
            bool: True if loading was successful, False otherwise.
        """
        pass
    
    @abc.abstractmethod
    def unload(cont: Container) -> bool:
        """
        Unload a container from the ship.

        Args:
            cont (Container): The container to unload.

        Returns:
            bool: True if unloading was successful, False otherwise.
        """
        pass
        

class ShipCapacity:
    """
    Represents the carrying capacity limits of a ship.

    Attributes:
        total_weight_capacity (int): Maximum total weight allowed.
        max_number_of_refrigerated_containers (int): Maximum refrigerated containers allowed.
        max_nuber_of_all_containers (int): Maximum number of containers overall.
        max_number_of_heavy_containers (int): Maximum heavy containers allowed.
        max_number_of_liquid_containers (int): Maximum liquid containers allowed.
        current_weight (int): Current total weight of loaded containers.
    """

    def __init__(self, total_weight: int, max_all: int, max_heavy: int, max_refrigerated: int, max_liquid: int):
        self.total_weight_capacity = total_weight
        self.max_number_of_refrigerated_containers = max_refrigerated
        self.max_nuber_of_all_containers = max_all
        self.max_number_of_heavy_containers = max_heavy
        self.max_number_of_liquid_containers = max_liquid
        self.current_weight = 0
    

class Ship:
    """
    Represents a ship with fuel, capacity limits, and containers.

    Attributes:
        ID (int): Ship identifier.
        fuel (float): Current fuel level.
        current_port (Port): The port where the ship is currently located.
        fuel_consumption_per_km (float): Base fuel consumption per km.
        capacity (ShipCapacity): Capacity restrictions for this ship.
        containers (list[Container]): List of currently loaded containers.
    """

    def __init__(self, ID: int, fuel: float, current_port: Port, fuel_consumption_per_km: float, capacity: ShipCapacity):
        self.ID = ID
        self.fuel = fuel
        self.current_port = current_port
        self.fuel_consumption_per_km = fuel_consumption_per_km
        self.capacity = capacity
        self.containers = []

    def amount_of_concrete_type(self, c_type: str) -> int:
        """
        Count containers of a specific type currently on the ship.

        Args:
            c_type (str): Container type ("basic", "heavy", "refrigerated", "liquid").

        Returns:
            int: Number of containers of the given type.
        """
        count: int = 0
        for c in self.containers:
            if c.get_container_type() == c_type:
                count += 1
        return count
            
    def check_limit(self, cont: Container) -> bool:
        """
        Check if loading a container would exceed capacity limits.

        Args:
            cont (Container): The container to check.

        Returns:
            bool: True if loading is possible, False otherwise.
        """
        c_type = cont.get_container_type()

        if len(self.containers) >= self.capacity.max_nuber_of_all_containers:
            return False

        if (self.capacity.current_weight + cont.weight) > self.capacity.total_weight_capacity:
            return False

        if c_type == "refrigerated":
            if self.amount_of_concrete_type("refrigerated") >= self.capacity.max_number_of_refrigerated_containers:
                return False
            
        elif c_type == "liquid":
            if self.amount_of_concrete_type("liquid") >= self.capacity.max_number_of_liquid_containers:
                return False
            
        elif c_type in ["heavy", "refrigerated", "liquid"]:
            if self.amount_of_concrete_type("heavy") + \
                self.amount_of_concrete_type("refrigerated") + \
                self.amount_of_concrete_type("liquid") >= self.capacity.max_number_of_heavy_containers:
                return False

        return True
        
    def get_current_containers(self) -> list:
        """
        Get a list of all containers currently on the ship, sorted by ID.

        Returns:
            list: List of containers sorted by ID.
        """
        return sorted(self.containers, key=lambda c: c.ID)
    
    def get_containers_by_type(self) -> dict:
        """
        Get containers grouped by type.

        Returns:
            dict: Dictionary with keys "basic_container", "heavy_container",
                  "refrigerated_container", "liquid_container".
        """
        containers_dict = {
            "basic_container": [],
            "heavy_container": [],
            "refrigerated_container": [],
            "liquid_container": []
        }

        for c in self.containers:
            c_type: str = c.get_container_type()
            if c_type == "basic":
                containers_dict["basic_container"].append(c)
            elif c_type == "heavy":
                containers_dict["heavy_container"].append(c)
            elif c_type == "refrigerated":
                containers_dict["refrigerated_container"].append(c)
            elif c_type == "liquid":
                containers_dict["liquid_container"].append(c)

        for key in containers_dict:
            containers_dict[key] = sorted(containers_dict[key], key=lambda c: c.ID)

        return containers_dict

    def re_fuel(self, new_fuel: float) -> None:
        """
        Add fuel to the ship.

        """
        self.fuel += new_fuel
        
    def unload(self, cont_id: int) -> bool:
        """
        Unload a container from the ship to the current port.

        Args:
            cont_id (int): The container ID to unload.

        Returns:
            bool: True if unloading was successful, False otherwise.
        """
        idx: int|None = None
        container = None
        for i, c in enumerate(self.containers):
            if c.ID == cont_id:
                idx = i
                container = c
                break
        if idx is not None and container:
            self.containers.pop(idx)
            self.capacity.current_weight -= container.weight
            print(f"After removing from ship {self.ID} object container is {container}")
            self.current_port.add_container(container)
            print(f"\nafter appending to current port coneiner: {container}")
            return True
        else:
            print(f"No such container by {cont_id}")
            return False
        
    def load(self, cont: Container) -> bool:
        """
        Load a container from the current port onto the ship.

        """
        if cont not in self.current_port.containers:
            return False

        if not self.check_limit(cont):
            return False

        self.containers.append(cont)
        self.current_port.delete_container(cont)
        print("container was succesfully loaded to ship")
        self.capacity.current_weight += cont.weight
        return True
    
    def sail_to(self, destination: Port) -> bool:
        """
        Sail the ship to another port if enough fuel is available.

        """
        distance: float = self.current_port.get_distance(destination)
        cont_consumption: float = 0
        for c in self.containers:
            cont_consumption += c.consumption()
        needed_fuel: float = (self.fuel_consumption_per_km + cont_consumption) * distance
        print(f"\ncounted fuel for trip is {needed_fuel}")
        if self.fuel >= needed_fuel:
            self.fuel -= needed_fuel
            
            self.current_port.outgoing_ship(self)
            destination.incoming_ship(self)
            
            self.current_port = destination
            print(f"\nship is gone to destination!!")
            return True
        else:
            print(f"ship failed to leave, it has fuel {self.fuel} and need {needed_fuel}")
            return False
