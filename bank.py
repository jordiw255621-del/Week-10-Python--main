class BankAccount:
    def __init__(self, name, initial_balance):
        if initial_balance < 0: # this is the constructor to initialise the attributes
            raise ValueError("Balance cannot initially be less than 0") # Error is raised if initial balance < 0
        self.name = name 
        self.balance = initial_balance

        
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount deposit cannot be negative, must be positive")
        self.balance = self.balance + amount
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount withdraw cannot be negative, must be positive")
        if amount > self.balance:
            raise ValueError("Amount is more than balance")
        self.balance = self.balance - amount

try:
    account = BankAccount("Achi", -500)
except ValueError as e:
    print("There is an error,", e)

account = BankAccount("Jordan", 600)

try:
    account.deposit(-100)
except ValueError as e:
    print("There is an error", e)

try:
    account.withdraw(700)
except ValueError as e:
    print("There is an error", e)
    
try:
    beforebalance = account.balance
    account.deposit(100)
    print(f"Account: {account.name}, Balance before deposit: {beforebalance}, Balance after deposit: {account.balance}")
except ValueError as e:
    print("Error", e)

try: 
    beforebalance = account.balance
    account.withdraw(500)
    afterbalance = account.balance
    print(f"Account: {account.name}, Before withdraw balance: {beforebalance} Balance after withdraw: {afterbalance}")
except ValueError as e:
    print("Error", e)