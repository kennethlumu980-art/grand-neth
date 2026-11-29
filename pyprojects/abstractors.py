"""class employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary

emp =employee("kenneth",1200)
print(emp.name) 
#print(emp.__salary)       

class wifi:
    def __init__(self,name,password):
        self.name=name
        self._password=password

class nearByWifi(wifi):
    def showPassowrd(self):
        print(f"name:{self.name} ----password{self._password}")
w=nearByWifi("griffindor","haken lane")
print(w.name)
#w.nearByWifi()

class Employee:
    def __init__(self, name, age):
        self.name = name       # public
        self._age = age        # protected

class SubEmployee(Employee):
    def show_age(self):
        print("Age:", self._age)   # Accessible in subclass

emp = SubEmployee("Ross", 30)
print(emp.name)        # Public accessible
emp.show_age()         # Protected accessed through subclass"""

class bankAccount:
    def __init__(self):
        self.balance=1000
    def _showBalance(self):
        print(f"balance:${self.balance}")
    def __updateBalance(self,amount):
        self.balance+=amount
    def __recordwithdraw(self,amount):
        self.balance-=amount    
    def deposit(self,amount):
        if amount>0:
            self.__updateBalance(amount)
            self._showBalance()

        else:
            print("invalid amount")
    def withdraw(self,amount):
        if amount<self.balance and amount>0:
            self.__recordwithdraw(amount)
            self._showBalance()
        else:
            print("Insufficient balance ")    



account=bankAccount()
account._showBalance()  
account.deposit(34000) 
account.withdraw(2000)         