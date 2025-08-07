class BankingSystem:
    def __init__(self):
        self.accounts = {}

    def view_all_accounts(self):
        if not self.accounts:
            print("No accounts found.")
        else:
            print("Account Records:")
            for acc_no, details in self.accounts.items():
                print(f"Account: {acc_no} | Name: {details['name']} | Balance: {details['balance']}")

    def create_account(self, acc_no, name, initial_deposit):
        try:
            if acc_no in self.accounts:
                print("Account number already exists.")
                return
            if not acc_no.strip() or not name.strip():
                raise ValueError("Account number and name cannot be empty.")
            deposit = float(initial_deposit)
            if deposit < 0:
                raise ValueError("Initial deposit must be non-negative.")
            self.accounts[acc_no] = {"name": name, "balance": deposit}
            print(f"Account '{acc_no}' created successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def deposit(self, acc_no, amount):
        try:
            if acc_no not in self.accounts:
                print("Account not found.")
                return
            amount = float(amount)
            if amount < 0:
                raise ValueError("Deposit amount must be non-negative.")
            self.accounts[acc_no]["balance"] += amount
            print(f"Deposited {amount}. New balance: {self.accounts[acc_no]['balance']}")
        except ValueError as e:
            print(f"Error: {e}")

    def withdraw(self, acc_no, amount):
        try:
            if acc_no not in self.accounts:
                print("Account not found.")
                return
            amount = float(amount)
            if amount < 0:
                raise ValueError("Withdrawal amount must be non-negative.")
            if self.accounts[acc_no]["balance"] < amount:
                raise ValueError("Insufficient balance.")
            self.accounts[acc_no]["balance"] -= amount
            print(f"Withdrawn {amount}. New balance: {self.accounts[acc_no]['balance']}")
        except ValueError as e:
            print(f"Error: {e}")

    def check_balance(self, acc_no):
        if acc_no not in self.accounts:
            print("Account not found.")
        else:
            print(f"Account: {acc_no} | Balance: {self.accounts[acc_no]['balance']}")

def main():
    bank = BankingSystem()
    while True:
        print("\n--- Banking System ---")
        print("1. View All Accounts")
        print("2. Create New Account")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Check Balance")
        print("6. Exit")
        choice = input("Enter choice (1-6): ")

        if choice == "1":
            bank.view_all_accounts()
        elif choice == "2":
            acc = input("Enter account number: ")
            name = input("Enter account holder name: ")
            dep = input("Enter initial deposit: ")
            bank.create_account(acc, name, dep)
        elif choice == "3":
            acc = input("Enter account number: ")
            amt = input("Enter deposit amount: ")
            bank.deposit(acc, amt)
        elif choice == "4":
            acc = input("Enter account number: ")
            amt = input("Enter withdrawal amount: ")
            bank.withdraw(acc, amt)
        elif choice == "5":
            acc = input("Enter account number: ")
            bank.check_balance(acc)
        elif choice == "6":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter between 1 and 6.")

if __name__ == "__main__":
    main()
