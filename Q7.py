""" Define a class BankAccount with attributes like account number, name, and balance.
Implement methods for deposit, withdrawal, and displaying account information. """

class BankAccount:
    
    def __init__(self, acc_no, name, balance=0.0):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ₹{amount:.2f}. New balance = ₹{self.balance:.2f}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print(f"Withdrawn ₹{amount:.2f}. New balance = ₹{self.balance:.2f}")

    def display_info(self):
        print("\n--- Account Information ---")
        print(f"Account Number : {self.acc_no}")
        print(f"Account Holder : {self.name}")
        print(f"Current Balance: ₹{self.balance:.2f}")
        print("---------------------------")



account = BankAccount(1001, "Rajesh Bhushan", 5000)


account.display_info()


account.deposit(1500)


account.withdraw(2000)


account.withdraw(6000)

account.display_info()
