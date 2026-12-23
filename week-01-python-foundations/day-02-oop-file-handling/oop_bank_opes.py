class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        # amount ko balance me add karo
        self.balance = self.balance + amount      
        pass

    def withdraw(self, amount):
    
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance = self.balance - amount
        pass

    def show_balance(self):
        print(self.balance)
        pass


# Test karne ke liye:
acc = BankAccount(1000)
acc.deposit(500)
acc.withdraw(200)
acc.deposit(30000)
acc.withdraw(5000)
acc.withdraw(26000)

acc.show_balance()