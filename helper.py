class Account:
    bank_name = "Python National Bank"
    def __init__(self,name,account_no,pin,account_type, balance):
        self.holder_name = name
        self.account_no = account_no
        self.account_type = account_type
        self.__pin = pin 
        self.__balance = balance
    
    def get_balance(self):
        return self.__balance
    
    def set_balance(self, amount):
        self.__balance = amount

    def get_pin(self):
        return self.__pin
    
    def set_pin(self, pin):
        self.__pin = pin
    def check_pin(self,pin):
        return self.__pin == pin
    def deposit(self,amount):
        self.__balance+=amount

    def withdraw(self,amount):
        print("Parent Account Withdraw Method")
        if amount <=0:
            print("amount should be greater than 0")
            return
        if amount >= self.__balance:
            print("Insufficiant Balance")
            return

        self.__balance-=amount

        print("Success")

    def display(self):
        print("name :",self.holder_name)
        print("Account No :",self.account_no)
        print("Account Type :",self.account_type)
        print("Balance :",self.__balance)

    def to_dict(self):
        return {
            "account_no":self.account_no,
            "holder_name":self.holder_name,
            "account_type":self.account_type,
            "balance":self.__balance,
            "pin":self.__pin
        }

class SavingAccount(Account):
    def __init__(self, name, account_no, pin, balance = 0, interest_rate = 5):
        super().__init__(name, account_no, pin, "saving",balance)
        self.interest_rate = interest_rate
    
    def display(self):
        super().display()
        print("Interest Rate :", self.interest_rate)
    
    def to_dict(self):
        data = super().to_dict()
        data["interest_rate"] = self.interest_rate
        return data

class CurrentAccount(Account):
    def __init__(self, name, account_no, pin,balance = 0, overdraft_limit=1000):
        super().__init__(name, account_no, pin, "current", balance)
        self.overdraft_limit = overdraft_limit
        
    def display(self):
        super().display()
        print("Over Draft Limit :", self.overdraft_limit)
    
    def withdraw(self, amount):
        print("Current Account Withdraw Method")
        if amount <=0:
            print("amount should be greater than 0")
            return
        # amount = 1000, balance=0, overdraft = 1000
        # if amount > self.get_balance() < 2000:
        #     print("balance should be greater then 2000")
        #     return
        
        overdraft_amount = self.get_balance()+self.overdraft_limit
        if amount > overdraft_amount:
            print("amount exceded by overdraft limit")
            return
        
        self.set_balance(self.get_balance()-amount)
        print("Transaction Successful")
    
    def to_dict(self):
        data = super().to_dict()
        data["overdraft_limit"] = self.overdraft_limit
        return data
