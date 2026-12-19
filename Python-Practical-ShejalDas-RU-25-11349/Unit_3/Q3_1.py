# Name: Shejal Das | Roll No: RU-25-11349 | Unit: 3 | Question: 3.1
# Multi-account banking application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_no, owner, balance=0):
        self._account_no = account_no
        self.owner = owner
        self.__balance = float(balance)
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(account_no):
        return account_no.isdigit() and len(account_no) >= 6

    def deposit(self, amount):
        if amount <= 0: print("Amount must be positive."); return
        self.__balance += amount
        self.history.append(f"Deposited {amount}")

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            print("Invalid amount or insufficient balance."); return
        self.__balance -= amount
        self.history.append(f"Withdrew {amount}")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer failed."); return
        self.__balance -= amount
        other.__balance += amount
        self.history.append(f"Transferred {amount} to {other.owner}")
        other.history.append(f"Received {amount} from {self.owner}")

    def show(self):
        print(self.owner, self._account_no, "Balance:", self.__balance)
        print("Transactions:", self.history)

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate

accounts = {}
while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Show 6.Update interest 0.Exit")
    choice = input("Choice: ")
    if choice == "0": break
    if choice == "1":
        number = input("Account number (at least 6 digits): ")
        if not BankAccount.validate_account(number) or number in accounts:
            print("Invalid or duplicate account number."); continue
        name = input("Owner name: ")
        balance = float(input("Opening balance: "))
        accounts[number] = BankAccount(number, name, balance)
    elif choice in ("2", "3", "5"):
        number = input("Account number: ")
        if number not in accounts: print("Account not found."); continue
        if choice == "2": accounts[number].deposit(float(input("Amount: ")))
        elif choice == "3": accounts[number].withdraw(float(input("Amount: ")))
        else: accounts[number].show()
    elif choice == "4":
        source = input("From account: ")
        target = input("To account: ")
        if source in accounts and target in accounts:
            accounts[source].transfer(accounts[target], float(input("Amount: ")))
        else: print("Account not found.")
    elif choice == "6":
        BankAccount.update_interest_rate(float(input("New rate (e.g. 0.05): ")))
        print("Interest rate:", BankAccount.interest_rate)
print("Total accounts created:", BankAccount.total_accounts)
