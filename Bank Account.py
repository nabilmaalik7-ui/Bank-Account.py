class Account():
    balance = ""
    deposit = ""
    withdraw = ""

    def __init__(self):
        print("Creating a new bank account...")
    def creating_account(self):
        self.balance = int(input("What is your balance: "))
        self.deposit = int(input("How much would you like to deposit: "))
        self.withdraw = int(input("How much would you like to withdraw: "))
    def display_account(self):
        print("Displaying your new balance...")
        print("Your current balance is " + str(self.balance))
        print("You have deposited: " + str(self.deposit))
        print("You have withdrawn: " + str(self.withdraw))
        print("Your new balance is: " + str(self.balance + self.deposit - self.withdraw))
    def feedback(self):
        self.feedback = input("Did you like the project: ")
    def display_feedback(self):
        print("Thanks for your feedback.")



bank_account = Account()
bank_account.creating_account()
bank_account.display_account()
bank_account.feedback()
bank_account.display_feedback()               
