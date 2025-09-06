"""
task 1: banking.py
should have a class called BankAccount. use pass
by default the bankaccount will create an account with 0 balance
the class should have the following methods: create_name, create_account, get_balance, get_account_type which is either savings or current
if the customer is having promo code then 2000 Naira will be added to his initial balance
from the normal account number generator, generate a random 10 digit account number
The normal transaction will be deposit and withdraw
create an instance of the class
Make the account to freezed and unfreezed
Normal transaction should not be allowed when the account is freezed but should be allowed when the account is unfreezed.
Account should either recieve deposit alert or withdraw alert when a transaction is made whether its through sms or email 
for those who choose to recieve both sms and email alert, they should recieve both alert when a transaction is made and for those who choose either sms or email alert, they should recieve only the alert they chose when a transaction is made

account.freeze_account()
account.unfreeze_account()
print("Account Name:", account.create_name())
print("Account Number:", account.create_account())
print("Account Balance:", account.get_balance())
print("Account Type:", account.get_account_type())

import random
"""
import random
class BankAccount:
    def __init__(self, name, account_type, promo_code=None):
        self.name = name
        self.account_type = account_type
        self.balance = 2000 if promo_code else 0
        self.account_number = self.generate_account_number()
        self.is_frozen = False
        self.alert_method = None

    def generate_account_number(self):
        return ''.join([str(random.randint(0, 9)) for _ in range(10)])

    def create_name(self):
        return self.name

    def create_account(self):
        return self.account_number

    def get_balance(self):
        return self.balance

    def get_account_type(self):
        return self.account_type

    def freeze_account(self):
        self.is_frozen = True
        return "Account is now frozen."

    def unfreeze_account(self):
        self.is_frozen = False
        return "Account is now unfrozen."

    def set_alert_method(self, method):
        if method in ['sms', 'email', 'both']:
            self.alert_method = method
            return f"Alert method set to {method}."
        else:
            return "Invalid alert method. Choose 'sms', 'email', or 'both'."

    def deposit(self, amount):
        if self.is_frozen:
            return "Transaction failed: Account is frozen."
        self.balance += amount
        self.send_alert("deposit", amount)
        return f"Deposited {amount}. New balance is {self.balance}."

    def withdraw(self, amount):
        if self.is_frozen:
            return "Transaction failed: Account is frozen."
        if amount > self.balance:
            return "Transaction failed: Insufficient funds."
        self.balance -= amount
        self.send_alert("withdraw", amount)
        return f"Withdrew {amount}. New balance is {self.balance}."

    def send_alert(self, transaction_type, amount):
        alert_message = f"{transaction_type.capitalize()} of {amount} made. New balance is {self.balance}."
        if self.alert_method == 'sms':
            print(f"SMS Alert: {alert_message}")
        elif self.alert_method == 'email':
            print(f"Email Alert: {alert_message}")
        elif self.alert_method == 'both':
            print(f"SMS Alert: {alert_message}")
            print(f"Email Alert: {alert_message}")  
        else:
            print("No alert method set.")
# Example usage
account = BankAccount("Timothy Apostle", "savings", promo_code="PROMO2024")
print("Account Name:", account.create_name())
print("Account Number:", account.create_account())
print("Account Balance:", account.get_balance())                
print("Account Type:", account.get_account_type())
print(account.set_alert_method('both'))
print(account.deposit(5000))
print(account.withdraw(2000))
print(account.freeze_account())
print(account.deposit(1000))
print(account.unfreeze_account())
print(account.withdraw(1000))
print(account.get_balance())        

