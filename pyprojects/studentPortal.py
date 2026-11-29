class Student:
    minimum_balance = 100000

    def __init__(self, name, student_number, balance=0):
        if balance < 0:
            raise ValueError("opening balance cannot be negative")
        self._balance = balance
        self.name = name
        self.student_number = student_number
        self.history = []

    @property
    def balance(self):
        return self._balance

    def _checker(self, amount):
        if amount <= 0:
            raise ValueError("amount should be greater than zero (0)")

    def deposit(self, amount):
        self._checker(amount)
        self._balance += amount
        self.history.append(("Deposit", amount, self._balance))
        return self._balance

    def withdraw(self, amount):
        self._checker(amount)
        if amount > self._balance:
            raise ValueError("insufficient funds")
        self._balance -= amount
        self.history.append(("Withdraw", amount, self._balance))
        return self._balance

    def transaction_history(self):
        for kind, amount, balance in self.history:
            print(f"{kind}: amount {amount:,.2f}, balance {balance:,.2f}")

    def __str__(self):
        return (f"{self.name} ({self.student_number}), "
                f"current account balance: {self.balance:,.2f}")

    def __repr__(self):
        return f"{self.__class__.__name__}({self.name!r}, {self.student_number!r}, {self.balance})"


class StudentSavings(Student):
    minimum_balance = 100000

    def withdraw(self, amount):
        self._checker(amount)
        if self._balance - amount < self.minimum_balance:
            raise ValueError("withdrawal would go below minimum balance")
        return super().withdraw(amount)

    def interest(self, rate):
        if rate <= 0:
            raise ValueError("rate should be greater than zero (0)")
        amount = self._balance * rate / 100
        self._balance += amount
        self.history.append(("Interest", amount, self._balance))
        return self._balance


# --- Regular student account ---
student1 = Student("jjuko emmanuel", "UMST00", 230000)
student1.deposit(5000)
student1.withdraw(200)
print(student1)
student1.transaction_history()

print()

# --- Savings account ---
s = StudentSavings("opio mark", "UMST01", 150000)
s.withdraw(20000)          # allowed: 130000 >= 100000
print(s)

try:
    s.withdraw(50000)      # blocked: would drop to 80000
except ValueError as e:
    print("Error:", e)

s.interest(5)              # adds 5% interest
print(s)
s.transaction_history()
print(repr(s))







class EmployeerAccount:
    mimimum_balance=10000000
    campanyName="PRIMIAL ENT."
    def __init__(self,name,employeeId,balance=0):
        self.name=name
        self.employeeId=employeeId
        if balance<0:
            raise ValueError("opening balalnce cannot be less than zero")
        self._balance=balance
        self.history =[]
    @property    
    def Balance(self):
        return self._balance
    def _validateAmount(self,amount):
        if amount<=0:
            raise ValueError ("ampunt must greater than zero")
        return amount

    def withDraw(self,amount):
        self._validateAmount(amount)
        if self._balance<amount:
            raise ValueError("amount cannot be less than current balance")
        self._balance-=amount
        self.history.append(("Withdraw",amount,self._balance))
        return self._balance
    def deposit(self,amount):
        self._validateAmount(amount)
        self._balance+=amount
        self.history.append(("Deposit",amount,self._balance))
        return self._balance
    
    def showHistory(self):
        for kind,amount,balance in self.history:
            print(f"Kind,{kind} amount:{amount} current balance:{balance}")
    def __str__(self):
        return f"{EmployeerAccount.campanyName} warmly congragulates her honest employee,{self.name} upon reaching UGX.{self._balance:,.2f} "
    def __repr__(self):
        return f"{self.__class__.__name__} ,{self.name!r} and {self.employeeId!r} with UGX.{self._balance}"

class SeniorEmployee(EmployeerAccount):
    #EmployeerAccount.mimimum_deposit
    def withDraw(self, amount):
        if self._balance-amount<EmployeerAccount.mimimum_balance:
            raise ValueError("balance must be greater than a aminimum balance of {EmployeerAccount.minimum_balance}")
        return super().withDraw(amount)
    def interestAllowed(self,rate):
        if rate<=0:
            raise ValueError("invalid rate")
        amount=self._balance*rate/100
        self._balance+=amount
        self.history.append(("Interest",amount,self._balance))
        super().showHistory()
        return self._balance

work1=EmployeerAccount("ssekaja francis","UB40",20000000)
work1.deposit(100000000)
work1.withDraw(50000)
print(work1)
work1.showHistory()
print(repr(work1))


worker2=SeniorEmployee("JUNJU PETERO","ST001",1000000000)
worker2.withDraw(5000000)
worker2.interestAllowed(5)
print(worker2)
worker2.showHistory()