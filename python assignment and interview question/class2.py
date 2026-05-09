class Bank:
    bankbalance=0
    def OpenAccount(self):
        self.__acno=input("Enter Account Number: ")
        self.__name = input("Enter Name: ")
        self.__balance =int(input("Enter Balance: "))
        Bank.bankbalance=Bank.bankbalance+self.__balance

        return self.__acno
 
    def ShowAccount(self):
        print("Account info: ", self.__acno,self.__name, self.__balance)

    @staticmethod
    def ShowBankBalance():
        print("Total Balance: ",Bank.bankbalance)
 
    @classmethod
    def ShowBankBal(cls):
        print("Total Balance: ", cls.bankbalance)

LC=dict()

while(True):
   newAccount =Bank()
   key = newAccount.OpenAccount()
   LC.setdefault(key,newAccount)
   ch=input("Add More y/n? ")
   if(ch=="n"):break

for newAccount in LC.values():
    newAccount.ShowAccount()
    
Bank.ShowBankBalance()
Bank.ShowBankBal()
