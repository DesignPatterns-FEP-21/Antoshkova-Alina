from bill import Bill
from customer import Customer
from operator import Operator

class Main:
    """
    Entry point of the program.
    Handles creation of operators, customers, and their interactions.
    """

    def __init__(self):
        self.cust = []
        self.op = []
        self.bills = []

    def setup(self):
        """Initialize operators, bills, and customers"""
        
        Kyivstar = Operator(0, 0.5, 0.2, 1.0, 10)
        Vodafon = Operator(1, 0.6, 0.25, 0.9, 15)
        self.op.append(Kyivstar)
        self.op.append(Vodafon)

        b1 = Bill(200)
        b2 = Bill(150)
        self.bills.append(b1)
        self.bills.append(b2)

        Alina = Customer(0, 'Alina', 18, Kyivstar, b1)
        Volodya = Customer(1, "Volodya", 16, Vodafon, b2)
        self.cust.append(Alina)
        self.cust.append(Volodya)

    def run(self):
        """Run the main program logic"""
        Alina, Volodya = self.cust

        print('Alina calls Volodya')
        Alina.talk(100, Volodya)
        print(f'Alinas bill now is {Alina.bill.currentDebt}')
        print(f'Volodyas bill now is {Volodya.bill.currentDebt}')

        print('\nAlina is sending messages to Volodya')
        Alina.message(6, Volodya)
        print(f'Alinas bill now is {Alina.bill.currentDebt}')
        print(f'Volodyas bill now is {Volodya.bill.currentDebt}')

        print('\nAlina pays her bills')
        Alina.bill.pay(40)
        print(f'Alinas bill now is {Alina.bill.currentDebt:.2f}')


if __name__ == "__main__":
    app = Main()
    app.setup()
    app.run()
