# Name: Priyansh Sahu | Roll No: RU-25-11039 | Unit: 3 | Question: 3.1
class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_no, name, balance=0):
        if not self.validate_account(account_no):
            raise ValueError("Account number must contain 8-16 digits")
        self._account_no = account_no
        self.name = name
        self.__balance = float(balance)
        self.transactions = [f"Opening balance: {self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(account_no):
        return account_no.isdigit() and 8 <= len(account_no) <= 16

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative")
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self.transactions.append(f"Deposit: {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            raise ValueError("Invalid amount or insufficient balance")
        self.__balance -= amount
        self.transactions.append(f"Withdrawal: {amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.transactions.append(f"Transfer to {other._account_no}: {amount:.2f}")

    def get_balance(self):
        return self.__balance

accounts = {}
while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Balance 6.History 7.Update interest 8.Account count 0.Exit")
    choice = input("Choice: ")
    try:
        if choice == "0":
            break
        elif choice == "1":
            number = input("8-16 digit account number: ")
            name = input("Name: ")
            balance = float(input("Opening balance: "))
            if number in accounts:
                print("Account already exists.")
            else:
                accounts[number] = BankAccount(number, name, balance)
                print("Account created.")
        elif choice in {"2", "3", "5", "6"}:
            number = input("Account number: ")
            account = accounts[number]
            if choice == "2":
                account.deposit(float(input("Amount: ")))
            elif choice == "3":
                account.withdraw(float(input("Amount: ")))
            elif choice == "5":
                print("Balance:", account.get_balance())
            else:
                print("\n".join(account.transactions))
        elif choice == "4":
            source = accounts[input("From account: ")]
            target = accounts[input("To account: ")]
            source.transfer(target, float(input("Amount: ")))
            print("Transfer complete.")
        elif choice == "7":
            BankAccount.update_interest_rate(float(input("New rate (e.g. 0.05): ")))
        elif choice == "8":
            print("Total accounts:", BankAccount.total_accounts)
        else:
            print("Invalid choice.")
    except (ValueError, KeyError) as error:
        print("Error:", error)
