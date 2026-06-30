class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        self.balance += amount
        self.history.append(f"Deposited {amount}")

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        self.history.append(f"Withdrew {amount}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(f"Transferred {amount} to {other.owner}")

    def add_interest(self, rate):
        interest = self.balance * rate / 100
        self.balance += interest
        self.history.append(f"Interest added {interest}")

    def get_balance(self):
        return self.balance

    def show_history(self):
        return self.history


a = BankAccount("A", 1000)
b = BankAccount("B", 500)

a.transfer(b, 200)
print(a.get_balance(), b.get_balance())
print(a.show_history())