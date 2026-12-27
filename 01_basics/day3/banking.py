class bankAccount:

    def __init__(self,name,number,balance):
        self.name = name
        self.number = number
        self.balance = balance

    def checkBalance(self):
        print(self.balance)
        return   

    def creditAmount(self,amount):
        if amount>0:
            self.balance +=amount
        else:
            return "input valid amount"
    def debitAmount(self,amount):
        if self.balance < amount:
            return "Insufficient balance"
        else:
            self.balance -= amount
            print("Withdrawl successfull")

account1 = bankAccount("Anurag","1235",500)
account1.checkBalance()
account1.creditAmount(60)
account1.checkBalance()