from operator import Operator
from bill import Bill

class Customer:
    """
    Represents a customer of a mobile operator.

    Each customer has an ID, name, age, operator, and a bill.
    Customers can make calls, send messages, and use the internet.
    """

    def __init__(self, ID: int, name: str, age: int, operator: Operator, bill: Bill):
        """
        Initialize a Customer instance.

        Args:
            ID (int): Unique identifier of the customer
            name (str): Name of the customer
            age (int): Age of the customer
            operator (Operator): The customer's operator
            bill (Bill): The customer's bill

        Returns:
            None
        """
        self.ID: int = ID
        self.name: str = name
        self.age: int = age
        # self.operators: List[Operator] = []
        self.operator: Operator = operator
        self.bill : Bill = bill
    
    def talk(self, minute: int, other: 'Customer'):
        """
        Make a call to another customer.

        Both customers are charged according to their operators' rates.
        Charges are only applied if their bill limits allow it.

        Args:
            minute (int): Duration of the call in minutes
            other (Customer): The other customer involved in the call

        Returns:
            None
        """
        cost_self: float = self.operator.calculate_talking_cost(minute, self)  
        if self.bill.check(cost_self):
            self.bill.add(cost_self)

    def message(self, quantity: int, other: 'Customer'):
        """
        Send messages to another customer.

        Only the sender pays for the messages.

        Args:
            quantity (int): Number of messages
            other (Customer): The recipient

        Returns:
            None
        """
        message_cost: float = self.operator.calculate_message_cost(quantity, self, other)
        if self.bill.check(message_cost):
            self.bill.add(message_cost)

    
    def connection(self, amount: int):
        """
        Use internet data.

        Args:
            amount (float): Amount of data in MB

        Returns:
            None
        """
        network_cost: float = self.operator.calculate_network_cost(amount)
        if self.bill.check(network_cost):
            self.bill.add(network_cost)
