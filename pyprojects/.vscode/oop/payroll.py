from abc import ABC ,abstractmethod

class Employee(ABC):
    def __init__(self,name,employee_id):
        self.name=name
        self.employee_id=employee_id
    @abstractmethod
    def calculate_pay(self):
        pass
    def __str__(self):
        return f"{self.name}({self.__class__.__name__})"
    def __It__(self,other):
        return self.calculate_pay()<other.calculate_pay()
class PermanentEmployee(Employee):
    def __init__(self, name, employee_id,monthly_salary):
        super().__init__(name, employee_id)  
        self.monthly_salary=monthly_salary
    def calculate_pay(self):
        tax=self.monthly_salary*0.06
        return self.monthly_salary-tax
class ContractEmployee(Employee):
    def __init__(self, name, employee_id,hourly_rate,hours_worked):
        super().__init__(name, employee_id)     
        self.hourly_rate=hourly_rate
        self.hours_worked=hours_worked
    def calculate_pay(self):

        return   self.hourly_rate*self.hours_worked
class Intern(Employee):
    def __init__(self, name, employee_id,allowance):
        super().__init__(name, employee_id)  
        self.allowance=allowance
    def calculate_pay(self):
        return self.allowance
class Consultant(Employee):
    def __init__(self, name, employee_id,monthly_fees):
        super().__init__(name, employee_id)          
        self.monthly_fees=monthly_fees
    def calculate_pay(self):
        return self.monthly_fees

class Payroll:
    def __init__(self,employees):
        self.employees=employees
    def generate_report(self):
        total=0
        print("\n---PAYROLL REPORT-----")
        for employee in self.employees:
            pay=employee.calculate_pay()
            print(employee,":",pay)
            total+=pay
        print("-"*12)
        print("TOTAL PAYROLL:",total) 

#creating employees
employee1=PermanentEmployee("Kenneth","UE/P/0001",200000000)
employee2=PermanentEmployee("AManya","UE/P/0011",205000000)
employee3=PermanentEmployee("Ken","UE/P/0001",120000)
employee4=PermanentEmployee("neth","UE/P/0001",211000000)
employee5=PermanentEmployee("Kieth","UE/P/0001",2004500)
employee6=ContractEmployee("Onana","UE/C/0001",500,4)
employee7=Consultant("Engoyo","UE/Co/0023",54400000)
payroll=Payroll([
    employee1,
    employee2,
    employee3,
    employee4,
    
    employee5,
    employee6,
    employee7
])

#generate report
payroll.generate_report()
#sort employees by salary
employees=[employee1,employee2,employee3,employee4,employee5,employee6,employee7]
employees.sort()
print("EMPLOYEE SORTED BY PAY")
for employee in employees:
    print(employee,employee.calculate_pay())
