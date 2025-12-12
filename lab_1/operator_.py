from customer import Customer
from bill import Bill

class Operator:
    """
    Represents a mobile operator with its pricing policies.

    This class stores the operator's ID, pricing details for calls, messages, 
    and internet usage, as well as discount rates applied under specific conditions.
    """

    def __init__(self, ID: int,  talkingCharge: float, messageCost: float, networkCharge: float, discountRate: float):
        """
        Initialize an Operator instance with pricing and discount information.

        Args:
            ID (int): Unique identifier for the operator
            talkingCharge (float): Cost per minute of talking
            messageCost (float): Cost per message
            networkCharge (float): Cost per MB of internet usage
            discountRate (int): Discount rate (percentage) for eligible conditions

        Returns:
            None
        """
        self.ID : int = ID
        self.talkingCharge : float = talkingCharge
        self.messageCost: float = messageCost
        self.networkCharge: float = networkCharge
        self.discountRate: float = discountRate
        
    def calculate_talking_cost(self, minute: int, customer: Customer):
        """
        Calculate the cost of talking for a customer.

        If the customer's age is under 18 or over 65, a discount is applied.

        Args:
            minute (int): Duration of the call in minutes
            customer (Customer): The customer making the call

        Returns:
            float: The total cost of the call
        """
        talking_cost: float = minute * self.talkingCharge
        if customer.age < 18 or customer.age > 65:
            talking_cost *= (100 - self.discountRate) / 100
        return talking_cost    
    
    def calculate_message_cost(self, quantity: int, customer: Customer, other: Customer):
        """
        Calculate the cost of sending messages.

        If both customers use the same operator, a discount is applied.

        Args:
            quantity (int): Number of messages
            customer (Customer): The sender
            other (Customer): The recipient

        Returns:
            float: The total cost of the messages
        """
        message_cost = quantity * self.messageCost
        if customer.operator == other.operator:
            message_cost *= (100 - self.discountRate) / 100
        return message_cost
    
    def calculate_network_cost(self, amount: int):
        """
        Calculate the cost of internet usage.

        Args:
            amount (float): Amount of data used in MB

        Returns:
            float: The total cost of the internet usage
        """
        network_cost: float = amount * self.networkCharge
        return network_cost
    