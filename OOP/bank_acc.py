"""Bank account:
    - customer name
    - account number
    - balance
    
    Functions:
    - deposit()
    - withdraw()
    - checkbal()
    - history()
"""

class BankAccount:
    def __init__(self, name, acc_no):
        self.name = name
        self.account = acc_no
        self.balance = 0.0
        self.history = []

    def deposit(self, amt):
        self.balance += amt
        self.history.append({
            'method':'deposit',
            'amount': amt,
        })

    def withdraw(self, amt):
        if (self.balance < amt):
            print("Insufficient balance")
            return
        else:
            self.balance -= amt
            self.history.append({
                'method' : 'withdraw', 
                'amount' : amt
            })

    def checkbal(self):
        return f"Your balance is {self.balance}"


ob1 = BankAccount("Ram", "1011")
ob1.deposit(1000)
ob1.withdraw(500)
print(ob1.checkbal())
for record in ob1.history:
    print(record)
