class RegForm:
    amount_to_be_paid = 50_000
    def __init__(self, firstname, lastname, address, amount):
        self.firstname = firstname
        self.lastname = lastname
        self.address = address
        self.amount_paid_by_student = amount
    def details(self):
        return f"Name: {self.firstname}\n{self.lastname}\nAddress: {self.address}\nAmount Paid: {self.amount_paid_by_student}"
    def welcome(self):
        return f"Welcome {self.firstname} {self.lastname} to Blockfuse Labs!"
    def balance(self):
        return RegForm.amount_to_be_paid - self.amount_paid_by_student
    def balanceCheck(self):
        if self.balance()== 0:
            return "You have paid in full"
        return f"Your balance is: {self.balance()}"

joseph = RegForm('joseph', 'doe', 'Jos 001 Street', 10_000)
dorcas = RegForm('dorcas', 'smith', 'freshers street', 50_000)
print("Student Registration Details")

print(joseph)
print(dorcas)
print(joseph.details())
print("Balance:", joseph.balance())
print(joseph.balanceCheck())
print(joseph.welcome())
print(dorcas.details())

print("Balance:", dorcas.balance())

print(dorcas.welcome())