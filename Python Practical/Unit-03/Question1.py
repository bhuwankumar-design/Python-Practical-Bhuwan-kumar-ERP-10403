# Q1:Multi-Account Banking Application

class BankAccount:

    total_accounts = 0
    interest_rate = 5

    def __init__(self, name, acc_no, balance):
        self.name = name
        self._acc_no = acc_no
        self.__balance = balance
        self.history = []

        BankAccount.total_accounts += 1

    
    @staticmethod
    def validate(acc_no):
        return acc_no.isdigit() and len(acc_no) == 10

    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposit: " + str(amount))
            print("Deposit Successful")
        else:
            print("Invalid Amount")

    
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdraw: " + str(amount))
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance")

    
    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount

            self.history.append("Transfer: " + str(amount))
            other.history.append("Received: " + str(amount))

            print("Transfer Successful")
        else:
            print("Transfer Failed")

    
    def check_balance(self):
        print("Balance:", self.__balance)

    
    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate
        print("Interest Rate Updated:", rate)

    
    def show_history(self):
        print("Transaction History:")
        for item in self.history:
            print(item)



accounts = {}

while True:

    print("\n----- BANKING SYSTEM -----")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Update Interest Rate")
    print("7. Show History")
    print("8. Total Accounts")
    print("9. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        name = input("Enter Name: ")
        acc_no = input("Enter Account Number: ")

        if BankAccount.validate(acc_no) and acc_no not in accounts:

            balance = float(input("Enter Initial Balance: "))

            if balance >= 0:
                accounts[acc_no] = BankAccount(name, acc_no, balance)
                print("Account Created Successfully")
            else:
                print("Invalid Balance")

        else:
            print("Invalid or Already Existing Account")

    elif choice == "2":

        acc_no = input("Enter Account Number: ")

        if acc_no in accounts:
            amount = float(input("Enter Amount: "))
            accounts[acc_no].deposit(amount)
        else:
            print("Account Not Found")

    elif choice == "3":

        acc_no = input("Enter Account Number: ")

        if acc_no in accounts:
            amount = float(input("Enter Amount: "))
            accounts[acc_no].withdraw(amount)
        else:
            print("Account Not Found")

    elif choice == "4":

        sender = input("Enter Sender Account: ")
        receiver = input("Enter Receiver Account: ")

        if sender in accounts and receiver in accounts and sender != receiver:
            amount = float(input("Enter Amount: "))
            accounts[sender].transfer(accounts[receiver], amount)
        else:
            print("Account Not Found")

    elif choice == "5":

        acc_no = input("Enter Account Number: ")

        if acc_no in accounts:
            accounts[acc_no].check_balance()
        else:
            print("Account Not Found")

    elif choice == "6":

        rate = float(input("Enter Interest Rate: "))
        BankAccount.update_rate(rate)

    elif choice == "7":

        acc_no = input("Enter Account Number: ")

        if acc_no in accounts:
            accounts[acc_no].show_history()
        else:
            print("Account Not Found")

    elif choice == "8":

        print("Total Accounts:", BankAccount.total_accounts)

    elif choice == "9":

        print("Thank You!")
        break

    else:
        print("Invalid Choice")