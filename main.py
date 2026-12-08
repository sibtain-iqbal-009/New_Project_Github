class bank_Sys:
    def __init__(self,account_holder,account_number,balance):
        self.account_holder=account_holder
        self.account_number=account_number
        self.__balance=balance
    def withdraw(self,amount):
        self.amount=amount
        if self.amount>0 and self.amount<=self.__balance:
            self.__balance-=self.amount
            print(f"transaction complete successfully ! of Rs.{self.amount}")
        else:
             print("invalid ! something strange occur!")
    def deposit(self,amount):
            self.amount=amount
            if self.amount>0:
                self.__balance+=self.amount
                print(f"deposit complete successfully ! of Rs.{self.amount}")
            else:
                print("invalid ! something strange occur!")

    def show_bal(self):
         return self.__balance
    
    def acc_info(self):
         print(f"Name    : {self.account_holder}")
         print(f"Acc No. : {self.account_number}")
         print(f"Bank Balance : {self.__balance}")

    
         
cus1=bank_Sys("sibtain",1001,1000000)
cus1.acc_info()
cus1.withdraw(20000)
cus1.deposit(100000999)
print("current balance : ",cus1.show_bal())