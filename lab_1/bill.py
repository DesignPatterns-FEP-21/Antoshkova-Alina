from operator import Operator
from customer import Customer

class Bill:
    """
    Represents a customer's bill.

    This class stores the limiting amount (maximum allowed debt) 
    and the current debt. It provides methods for checking, adding, 
    paying, and modifying the bill.
    """

    def __init__(self, limitingAmount: int):
        """
        Initialize a Bill with a limit and zero debt.

        Args:
            limitingAmount (float): Maximum allowed debt

        Returns:
            None
        """
        self.limitingAmount: int = limitingAmount
        self.currentDebt: float = 0.0
        
    def check(self, amount: int):
        """
        Check whether a new charge can be added without exceeding the limit.

        Args:
            amount (float): The amount to be checked

        Returns:
            bool: True if allowed, False if it exceeds the limit
        """
        if self.currentDebt + amount > self.limitingAmount:
            return False
        else:
            return True
        
    def add(self, amount: int):
        """
        Add a new charge to the current debt.

        Args:
            amount (float): The amount to add

        Returns:
            None
        """
        if self.check(self, amount):
            self.currentDebt += amount
        
    def pay(self, amount: int):
        """
        Pay part or all of the current debt.

        Args:
            amount (float): The payment amount

        Returns:
            None
        """
        self.currentDebt -= amount
        if self.currentDebt < 0:
            self.currentDebt = 0
            
    def change_the_limit(self, amount: int):
        """
        Change the bill's debt limit.

        Args:
            amount (float): New debt limit

        Returns:
            None
        """
        self.limitingAmount = amount