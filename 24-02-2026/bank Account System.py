class BankAccount:
    def __init__(self, account_holder, name, balance):
        self.account_holder = account_holder
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
            print("Updated Balance:", self.balance)
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
            print("Remaining Balance:", self.balance)
        else:
            print("Insufficient balance!")

    def get_balance(self):
        return self.balance


class LoanFacility:
    def __init__(self, loan_amount, interest_rate, loan_duration):
        self.loan_amount = loan_amount
        self.interest_rate = interest_rate
        self.loan_duration = loan_duration

    def calculate_interest(self):
        simple_interest = (
            self.loan_amount *
            self.interest_rate *
            self.loan_duration
        ) / 100
        return simple_interest

    def total_payable_amount(self):
        return self.loan_amount + self.calculate_interest()


class OnlineBanking:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, input_username, input_password):
        if self.username == input_username and self.password == input_password:
            print("Login Successful ")
        else:
            print("Invalid Credentials ")

    def change_password(self, new_password):
        self.password = new_password
        print("Password updated successfully")


class PremiumCustomerAccount(BankAccount, LoanFacility, OnlineBanking):
    def __init__(self, account_holder, name, balance,
                 loan_amount, interest_rate, loan_duration,
                 username, password):

        BankAccount.__init__(self, account_holder, name, balance)
        LoanFacility.__init__(self, loan_amount, interest_rate, loan_duration)
        OnlineBanking.__init__(self, username, password)

    def display_all_details(self):
        print("\n----- Account Details -----")
        print("Account Holder ID:", self.account_holder)
        print("Name:", self.name)
        print("Balance:", self.balance)
        print("Loan Amount:", self.loan_amount)
        print("Interest Rate:", self.interest_rate)
        print("Loan Duration:", self.loan_duration, "years")
        print("Total Loan Payable:", self.total_payable_amount())
        print("Username:", self.username)
