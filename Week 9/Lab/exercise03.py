class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance if balance >= 0 else 0 # just set to default value of 0 if balance is negative

    def deposit(self, amount):
        if amount >0:
            self.balance += amount # add the deposit amount to the balance if it is an above zero value
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount >0:
            if amount <= self.balance:
                self.balance -= amount # subtract the withdrawal amount from balance if it is an above zero value and less than or equal to the balance
            else:
                print("Insufficient funds.")
        else:
            print("Withdrawal amount must be positive.")

    def check_balance(self):
        return self.balance

    def display_info(self):
        return f"Hello, {self.name}, Your current balance is £{self.balance:.2f}"

customer1 = BankAccount("Kevin", 1000)
customer1.deposit(500) # Positive balance £1500 after deposit
customer1.withdraw(200) # Balance will be £1300 after withdrawal
print(customer1.display_info())

customer2 = BankAccount("Alice", -100) # Negative balance
customer2.deposit(300) # Balance will then be £200
customer2.withdraw(500) # It should print "Insufficient funds."
print(customer2.display_info())