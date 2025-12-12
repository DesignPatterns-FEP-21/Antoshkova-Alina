from __future__ import annotations
import math
import abc
from typing import List, TYPE_CHECKING

from container import Container

if TYPE_CHECKING:
    from ship import Ship
   

class IPort(abc.ABC):
    """
    Interface for Port objects.

    Defines the required methods for any port implementation:
    - incoming_ship
    - outgoing_ship
    """

    @abc.abstractmethod
    def incoming_ship(s: Ship):
        """
        Handle arrival of a ship to the port.

        Args:
            s (Ship): The arriving ship.
        """
        pass
    
    @abc.abstractmethod
    def outgoing_ship(s: Ship):
        """
        Handle departure of a ship from the port.

        Args:
            s (Ship): The departing ship.
        """
        pass
    

class Port(IPort):
    """
    Represents a port where ships can dock and containers are stored.

    Attributes:
        ID (int): Unique identifier for the port.
        latitude (float): Latitude coordinate of the port.
        longitude (float): Longitude coordinate of the port.
        containers (list[Container]): List of containers currently stored in the port.
        history (list[Ship]): List of ships that have visited this port.
        current (list[Ship]): List of ships currently docked at this port.
    """

    def __init__(self, ID: int, latitude: float, longitude: float):
        self.ID: int = ID
        self.latitude: float = latitude
        self.longtitude: float = longitude
        self.containers: List[Container] = []
        self.history: List[Ship] = []
        self.current: List[Ship] = [] 

    def get_distance(self, other: 'Port') -> float:
        """
        Calculate the distance between this port and another port using the Haversine formula.

        Args:
            other (Port): The other port.

        Returns:
            float: Distance in kilometers.
        """
        R = 6371.0

        lat1_rad = math.radians(self.latitude)
        lon1_rad = math.radians(self.longtitude)
        lat2_rad = math.radians(other.latitude)
        lon2_rad = math.radians(other.longtitude)

        delta_lat = lat2_rad - lat1_rad
        delta_lon = lon2_rad - lon1_rad

        a = math.sin(delta_lat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(delta_lon / 2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

        distance = R * c
        return distance
    
    def outgoing_ship(self, s: Ship):
        """
        Register a ship as departed from the port.

        Args:
            s (Ship): The ship leaving the port.

        Raises:
            ValueError: If the ship has already visited this port before.
        """
        if s in self.history:
            raise ValueError("This ship has already visited this port before")
        else:
            self.history.append(s)
        
    def incoming_ship(self, s: Ship):
        """
        Register a ship as arriving at the port.

        Args:
            s (Ship): The arriving ship.
        """
        self.current.append(s)
        
    def add_container(self, cont: Container) -> None:
        """
        Add a container to the port.

        Args:
            cont (Container): The container to add.
        """
        self.containers.append(cont)
        print(f"\ncontainer now on the port {self.ID}")
        
    def delete_container(self, cont: Container) -> None:
        """
        Remove a container from the port.

        Args:
            cont (Container): The container to remove.
        """
        if cont in self.containers:
            self.containers.remove(cont)
        
    def add_ship(self, ship: Ship) -> None:
        """
        Add a ship to the list of current ships in the port.

        Args:
            ship (Ship): The ship to add.
        """
        self.current.append(ship)
        
    def delete_ship(self, ship: Ship) -> None:
        """
        Remove a ship from the list of current ships in the port.

        Args:
            ship (Ship): The ship to remove.
        """
        if ship in self.current: 
            self.current.remove(ship)
