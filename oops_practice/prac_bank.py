
class bank:
    def __init__(self,balance):
        self.balance = balance
    def deposit(self,amount):
        if amount > 0:
             self.balance += amount

    def withdrawl(self,amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
        else:
            print("Invalid or Insufficient amount")

    def check_balance(self):
        print("amount in your bank :",self.balance)

b = bank(1000)
b.balance = 50000

# b.deposit(500)
# b.withdrawl(2000)
b.check_balance()
    
    
           