class BankAccount:
    def __init__(self, owner, balance):
        self.__owner = owner
        self.__balance = balance
        self.__transaction_history = []
    
    def get_owner(self):
        return self.__owner
    
    def get_balance(self):
        return self.__balance
    
    def get_transaction_history(self):
        return self.__transaction_history
    
    def set_owner(self, owner):
        if isinstance(owner, str) and len(owner) > 0:
            self.__owner = owner
        else:
            print("Invalid owner name!")

    def set_balance(self, balance):
        if balance >= 0:
            self.__balance = balance
        else:
            print("Invalid balance!")
    
    def _set_balance(self, amount):
        self.__balance = amount

    def __str__(self):
        return f"[Bank] {self.__owner} | Balance: ${self.__balance}"
    
    def deposit(self, amount):
        if amount >= 0:
            self.__balance += amount
            self.__transaction_history.append(f"+ Deposited: ${amount}")
            print(f"Deposit succesful! New balance: {self.__balance}")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if self.__balance >= amount and amount >=0:
            self.__balance -= amount
            self.__transaction_history.append(f"- Withdrawn: ${amount}")
            print(f"Withdraw succesful! New balance: {self.__balance}")
        else:
            print("Not enough money!")
    
    def get_history(self):
        print("Transaction history:")
        for transaction in self.__transaction_history:
            print(transaction)

class SavingsAccount(BankAccount):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.__interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_balance() * self.__interest_rate
        self.deposit(interest)  # use existing deposit method!
        print(f"Interest added: ${interest}")
    
    def __str__(self):
        rate_percent = self.__interest_rate * 100
        return f"[Savings] {self.get_owner()} | Balance: ${self.get_balance()} | Rate: {rate_percent}%"


class CurrentAccount(BankAccount):
    def __init__(self, owner, balance, overdraft_limit):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if self.get_balance() - amount >= -self.overdraft_limit:
            self._set_balance(self.get_balance() - amount)  # update balance!
            print(f"Withdrawn: ${amount} | Balance: ${self.get_balance()}")
        else:
            print("Exceeds overdraft limit!")
    
    def __str__(self):
        return  f"[Current] {self.get_owner()} | Balance: ${self.get_balance()} | Overdraft: {self.overdraft_limit}"


# test BankAccount
acc = BankAccount("Patrycija", 500)
acc.deposit(500)
acc.withdraw(200)
acc.withdraw(5000)
print(acc)
acc.get_history()

print()

# test SavingsAccount
savings = SavingsAccount("Patrycija", 2000, 0.05)
savings.deposit(1000)
savings.add_interest()
print(savings)

print()

# test CurrentAccount
current = CurrentAccount("Patrycija", 500, 1000)
current.withdraw(1200)
current.withdraw(500)
print(current)