class Account:
    bank_name = "Python National Bank"
    def __init__(self,name,account_no,pin,account_type):
        self.holder_name = name
        self.account_no = account_no
        self.account_type = account_type
        self.__pin = pin 
        self.__balance = 0
    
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
    def to_dict(self):
        return {
            "account_no":self.account_no,
            "holder_name":self.holder_name,
            "account_type":self.account_type,
            "balance":self.__balance,
            "pin":self.__pin
        }

class SavingAccount(Account):
    def __init__(self, name, account_no, pin, interest_rate = 5):
        super().__init__(name, account_no, pin, "saving")
        self.interest_rate = interest_rate

class CurrentAccount(Account):
    def __init__(self, name, account_no, pin, overdraft_limit=1000):
        super().__init__(name, account_no, pin, "current")
        self.overdraft_limit = overdraft_limit
