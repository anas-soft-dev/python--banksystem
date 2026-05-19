from account import SavingAccount,CurrentAccount

class BankSystem:
    accounts = {}

    def create_account(self):
        print("="*10+"CREATE ACCOUNT"+"="*10)
        account_no = input("enter account no : ")
        if account_no in self.accounts:
            print("account number already taken")
            return
        
        while True:
            print("1 -> Saving Account")
            print("2 -> Current Account")
            choice = input("Choice : ").strip()
            if choice in ["1","2"] :
                break
            else:
                print("invalid choice")
        
        name = input("enter name : ").strip()
        pin = input("enter pin (4-digit) : ").strip()

        if choice == "1":
            account = SavingAccount(name,account_no,pin)
        elif choice is "2":
            account = CurrentAccount(name,account_no,pin)
        
        self.accounts[account_no] = account

        print("account Created")
    
    def get_account_list(self):
        print("="*10+"ACCOUNT LIST"+"="*10)
        for account in self.accounts.values():
            print(account.to_dict())
    
    def deposit(self):
        account_no = input("enter account no : ")

        if account_no not in self.accounts:
            print("account does not exist")
            return
        
        pin  = input("enter 4-digit pin").strip()
        account  = self.accounts[account_no]
        if not account.check_pin():
            print("invalid pin")
            return
        
        amount = int(input("enter ammount to deposit : "))

        if amount <= 0:
            print("invalid amount")
            return
        
        account.deposit(amount)

        print("amount deposited")







    def run(self):
        while True:
            print("="*20+Account.bank_name+"="*20)
            print("1 => Create Account")
            print("2 => List Account")
            print("3 => Deposit Amount")
            print("0 => Exit")

            choice = input("choice : ")
            match choice:
                case "1":
                    self.create_account()
                case "2":
                    self.get_account_list()
                case "3":
                    self.deposit()
                case "0":
                    exit()
                case _:
                    print("invalide choice")

b = BankSystem()
b.run()

