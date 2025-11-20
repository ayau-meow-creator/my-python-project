# Account класынан SavingsAccount және CheckingAccount
# туынды кластарын жасаңыз.
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} қосылды. Баланс: {self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} алынды. Қалған баланс: {self.balance}")
        else:
            print("Қаржы жеткіліксіз.")


class SavingsAccount(Account):
    pass  # ештеңе өзгертілмейді, тек мұрагерлік


class CheckingAccount(Account):
    pass  #  ештеңе өзгертілмейді


# Мысал
s = SavingsAccount("Аyaulym", 1000)
s.deposit(200)
s.withdraw(500)

c = CheckingAccount("Aiberik", 500)
c.deposit(100)
c.withdraw(700)
