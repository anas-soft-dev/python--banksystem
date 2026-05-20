from helper import SavingAccount,CurrentAccount, Account
import os
import json
class BankSystem:
    accounts = {}

    def create_account(self):
        print("="*10+"CREATE ACCOUNT"+"="*10)
        
        print("1 -> Saving Account")
        print("2 -> Current Account")
        choice = input("Choice : ").strip()
        if choice == "1" :
            account_no = "sav-" + input("enter account no : sav-").strip()
        elif choice == "2":
            account_no = "crt-" + input("enter account no : crt-").strip()
        else:
            print("invalid choice")
            return
        
        if account_no in self.accounts:
            print("account number already taken")
            return

        name = input("enter name : ").strip()
        pin = input("enter pin (4-digit) : ").strip()

        if choice == "1":
            account = SavingAccount(name,account_no,pin)
        elif choice == "2":
            account = CurrentAccount(name,account_no,pin)
        
        self.accounts[account_no] = account

        print("account Created")
    
    def get_account_list(self):
        print("="*10+"ACCOUNT LIST"+"="*10)
        for account in self.accounts.values():
            account.display()
    
    def deposit(self):
        account_no = input("enter account no : ")

        if account_no not in self.accounts:
            print("account does not exist")
            return
        
        pin  = input("enter 4-digit pin").strip()
        account  = self.accounts[account_no]
        if not account.check_pin(pin):
            print("invalid pin")
            return
        
        amount = int(input("enter ammount to deposit : "))

        if amount <= 0:
            print("invalid amount")
            return
        
        account.deposit(amount)

        print("amount deposited")

    def withdraw(self):
        account_no = input("enter account no : ")

        if account_no not in self.accounts:
            print("account does not exist")
            return
        
        pin  = input("enter 4-digit pin : ").strip()
        account  = self.accounts[account_no]
        if not account.check_pin(pin):
            print("invalid pin")
            return
        while True:
            try:
                amount = int(input("enter amount to withdraw : "))
            except Exception:
                print("invalid amount")
            else:
                break

        account.withdraw(amount)

    def find_account(self):
        print("1 -> Saving Account")
        print("2 -> Current Account")
        choice = input("Choice : ").strip()
        if choice == "1" :
            account_no = "sav-" + input("enter account no : sav-").strip()
        elif choice == "2":
            account_no = "crt-" + input("enter account no : crt-").strip()
        else:
            print("invalid choice")
            return

        if account_no not in self.accounts:
            print("account does not exist")
            return
        
        account  = self.accounts[account_no]

        account.display()
    
    def to_dict(self):
        return [account.to_dict() for account in self.accounts.values()]
    
    def dump(self):
        with open("accounts.json","w") as file:
            json.dump(self.to_dict(),file,indent=4)
    
    def load(self):
        with open("accounts.json","r") as file:
            data = json.load(file)
            for record in data:
                if record['account_type'] == "saving":
                    account = SavingAccount(record["holder_name"],
                                            record["account_no"],
                                            record["pin"],
                                            record["balance"],
                                            record["interest_rate"])
                elif record['account_type'] == "current":
                    account = CurrentAccount(record["holder_name"],
                                            record["account_no"],
                                            record["pin"],
                                            record["balance"],
                                            record["overdraft_limit"])
                self.accounts[account.account_no] = account


    def run(self):
        self.load()
        while True:
            print("="*20+Account.bank_name+"="*20)
            print("1 => Create Account")
            print("2 => List Account")
            print("3 => Deposit Amount")
            print("4 => Withdraw Amount")
            print("5 => Find Account")
            print("0 => Exit")

            choice = input("choice : ")
            match choice:
                case "1":
                    self.create_account()
                case "2":
                    self.get_account_list()
                case "3":
                    self.deposit()
                case "4":
                    self.withdraw()
                case "5":
                    self.find_account()
                case "0":
                    exit()
                case _:
                    print("invalide choice")
            input("enter ...")
            self.dump()
            os.system("cls")

b = BankSystem()
b.run()

