import abc

class Container(abc.ABC):
    """
    Abstract base class for containers.

    Attributes:
        ID (int): Container identifier.
        weight (int): Weight of the container.
    """

    def __init__(self, ID: int, weight: int):
        self.weight: int = weight
        self.ID: int = ID
        
    @abc.abstractmethod
    def consumption(self) -> float:
        """
        Calculate the fuel consumption coefficient for this container.

        Returns:
            float: Fuel consumption multiplier.
        """
        pass
    
    def __eq__(self, other: 'Container') -> bool:
        """
        Check if this container is equal to another container.

        Args:
            other (Container): Another container to compare.

        Returns:
            bool: True if equal, False otherwise.
        """
        if other.ID == self.ID and type(self) is type(other) and other.weight == self.weight:
            return True
        else:
            return False
        
    def get_container_type(self) -> str:
        """
        Get the type of the container as a string.

        Returns:
            str: Type of container ("refrigerated", "liquid", "heavy", "basic").
        """
        if isinstance(self, RefrigeratedContainer):
            return "refrigerated"
        elif isinstance(self, LiquidContainer):
            return "liquid"
        elif isinstance(self, HeavyContainer):
            return "heavy"
        else:
            return "basic"
        
    def __str__(self) -> str:
        return f"Container {self.ID}, weight={self.weight}"


class BasicContainer(Container):
    """
    A basic container with no special restrictions.

    Fuel consumption multiplier = 2.50 * weight
    """

    def __init__(self, ID: int, weight: int):
        super().__init__(ID, weight)
        if self.weight > 3000:
            raise ValueError("Weight of BasicContainer must not exceed 3000 (use HeavyContainer otherwise).")
        
    def consumption(self) -> float:
        return 2.50 * self.weight


class HeavyContainer(Container):
    """
    A heavy container, must weigh more than 3000.

    Fuel consumption multiplier = 3.00 * weight
    """

    def __init__(self, ID: int, weight: int):
        super().__init__(ID, weight)
        if self.weight <= 3000:
            raise ValueError("Weight of HeavyContainer must exceed 3000.")
    
    def consumption(self) -> float:
        return 3.00 * self.weight
    

class RefrigeratedContainer(HeavyContainer):
    """
    A refrigerated container, derived from HeavyContainer.

    Fuel consumption multiplier = 5.00 * weight
    """

    def __init__(self, ID: int, weight: int):
        super().__init__(ID, weight)
    
    def consumption(self) -> float:
        return 5.00 * self.weight
    

class LiquidContainer(HeavyContainer):
    """
    A liquid container, derived from HeavyContainer.

    Fuel consumption multiplier = 4.00 * weight
    """

    def __init__(self, ID: int, weight: int):
        super().__init__(ID, weight)
    
    def consumption(self) -> float:
        return 4.00 * self.weight



def create_container(data: dict) -> Container:
    """
    Factory function to create the correct type of container from JSON data.

    Args:
        data (dict): Dictionary with keys "id", "weight", "type".

    Returns:
        Container: An instance of the correct container subclass.
    """
    c_type = data.get("type", "basic")
    ID = data["id"]
    weight = data["weight"]

    if c_type == "basic":
        if weight > 3000:
            raise ValueError("BasicContainer weight must not exceed 3000")
        return BasicContainer(ID, weight)

    elif c_type == "heavy":
        if weight <= 3000:
            raise ValueError("HeavyContainer weight must exceed 3000")
        return HeavyContainer(ID, weight)

    elif c_type == "liquid":
        if weight <= 3000:
            raise ValueError("LiquidContainer weight must exceed 3000")
        return LiquidContainer(ID, weight)

    elif c_type == "refrigerated":
        if weight <= 3000:
            raise ValueError("RefrigeratedContainer weight must exceed 3000")
        return RefrigeratedContainer(ID, weight)

    else:
        raise ValueError(f"Unknown container type: {c_type}")
