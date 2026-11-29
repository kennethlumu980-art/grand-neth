"""

class portalAccount:
    def __init__(self,studentName,tutionBalance):
        self.studentName=studentName
        self.tutionBalance=tutionBalance

    def deposit(self,amount):
        if amount<=0:
            raise ValueError("invalid amount")
        else:
            self.tutionBalance+=amount
    def withdraw(self,amount):
        if amount>self.tutionBalance or amount<=0:
            raise ValueError("invalid amount")
        else:
            self.tutionBalance-=amount
    def __str__(self):
        return (f"Dear ,{self.studentName} . Your account Balance is ugx.{self.tutionBalance:,.2f}")       
studentAccount1=portalAccount("KASUMBA RICHARD",100000)
studentAccount1.deposit(500000)
studentAccount1.withdraw(12000)
print(studentAccount1)


class animal:
    def __init__(self,name):
        self.name=name

    def sound(self):
        return "animal sound"
class dog(animal):
    def __init__(self,name,breed):
        super().__init__(name)
        self.breed=breed
        
d=dog("police","namaaso")
print(d.name,d.breed)
             

class temp:
    def __init__(self,cel):
        self.cel=cel

    @property
    def toCel(self):
        return self._cel
    @toCel.setter
    def toCel(self,value):
        if value<-273:
            raise ValueError("invalid")
        self._cel=value

t=temp(20)
t.toCel=25        

print(t.toCel())

class A:
    def __init__(self):
           print("a")
    def feature1(self):
        print("feature 1 is working")

    def feature2(self):
        print("feature 2 is working")

class B:
             def __init__(self):
                    super().__init__()
                    print("B")
             def feature3(self):
                    print("feature 3 is working")
            
             def feature4(self):
                    print("feature 4 is working")
class C(A,B):
       def __init__(self):
              super().__init__()
              print("c")  
       def feat(self):
              super().feature3()                         
            
a1=C()
a1.feature1()
a1.feat()


class studentAccount:
    school="makerere"
    def __init__(self,balance=0,amount=0,name=""):
        self.balance=balance
        self.amount=amount
        self.name=name
    def withDraw(self):
         self.balance += self.amount
         return self.balance
    def do(self):
        return f"Dear ,{self.name} your account balance is {self.balance}"

kenneth=studentAccount(34,"kenneth katongole")

print(kenneth)
print(kenneth.school)


print(kenneth.name)
print(kenneth.balance)

print(kenneth.do())

class Student:
    pass_mark=50
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def hass_passed(self):
        return self.marks>=Student.pass_mark
    @classmethod
    def from_str(cls,text):
        name,marks=text.split(",")
        return cls(name,int(marks))
    @staticmethod
    def is_valide(value):
        return 0<=value<=100
a=Student.from_str("kato,22")
print(a.hass_passed())
print(Student.is_valide(233))     


class Students:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    @property
    def marks(self):
        return self._marks
    @marks.setter
    def marks(self,value):
        if not 0<=value<=100:
            raise ValueError("invalid ")   
        self._marks=value
    @property
    def grade(self):
        return "pass" if self._marks>=50 else "fail"

s= Students("waswa",55) 
s.marks=59
print(s.grade)
s.marks=43
s.grade="excellent"
print()          

from functools import total_ordering
@total_ordering
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def __eq__(self,other):
        if not isinstance(other,Student):
            return NotImplemented
        return self.marks==other.marks    
    def __It__(self, other):
        if not isinstance(other,Student):
            return NotImplemented
        return self.marks<other.marks
    def __str__(self):
        return f"{self.name} scored {self.marks}"
    def __repr__(self):
        return f"Student(name={self.name!r},marks={self.marks})"

s= Student("kato",67)
a=Student("winie",90)
print(a==s)    
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def introduce(self):
        return f"my name is {self.name} and am {self.age} years old."     

class Student(Person):
    def __init__(self, name, age,course):
        super().__init__(name, age)
        self.course=course
    def study(self):
        return f"my name is{self.name} ,{self.age} studying {self.course}"
class Lecturer(Person):
    def __init__(self,name,age,department):
        super().__init__(name,age)
        self.department=department
    def dept(self):
        base=super().introduce()
        return f"{base} and i work in {self.department} department" 
       

a=Student("kenneth",56,"BSSE")
print(a.study())  
b=Lecturer("Dr.kato Mpanga",45,"Water")
print(b.dept())

class Account:
    def __init__(self,balance):
        self.balance=balance

    def monthly_fee(self):
        return 0
        
class SavingsAccount:
    def __init__(self,balance):
        self.balance=balance

    def monthly_fee(self):
        return 0        

class CurrentAccount:
    def __init__(self,balance):
        self.balance=balance

    def monthly_fee(self):
        return 500000
      
class PremiumAccount:
    def __init__(self,balance):
        self.balance=balance

    def monthly_fee(self):
        return self.balance*0.01

accounts=[SavingsAccount(20000000),CurrentAccount(100000000),PremiumAccount(1200000)]
total=0
for acc in accounts:
    total+=acc.monthly_fee()
print(f"{total:,.2f}")    
      

class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

class Course:
    def __init__(self,title):
        self.title=title
        self.students=[]
    def enroll(self,student):
        self.students.append(student)
    def average(self):
        if not self.students:
            return 0
        return sum(s.marks for s in self.students)/len(self.students) 
py=Course("python 112")
py.enroll(Student("kaguta mathius",45))
py.enroll(Student("samujju nhgaja",45))
print(py.average())    

#abc
from abc import ABC, abstractmethod
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self,amount):
        #take payment subclasses decide how
    def receipt(self,amount):
        return f"paid {amount} using {self.__class__.__name__}"
class MobileMoney(PaymentMethod):
    def pay(self,amount):
        return f"Mobile Money request sent for {amount}"
class Card(PaymentMethod):
    def pay(self,amount):
        return f"Card Charged {amount}"
                
for method in [MobileMoney(),Card()]:
    print(method.pay(500000))
    print(method.receipt(500000))
    """

import json
class JsonMixin:
    def to_json(self):
        return json.dumps(self.__dict__)
class Student(JsonMixin):
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
print(Student("lihsa",90).to_json()) 
           #mixins add one focused ability
           
class A:
    def __init__(self,**kwargs):
        print("A starts")
        super().__init__(**kwargs) 
class B:
    def __init__(self,**kwargs):
        print("B starts")
        super().__init__(**kwargs) 
class C(A,B):
    def __init__(self,**kwargs):
        print("C starts")
        super().__init__(**kwargs) 
C()                                 

from dataclasses import dataclass,field
@dataclass
class Student:
    name:str
    marks:int=0
    courses:list=field(default_factory=list)
    def passed(self):
        return self.marks>=50
a=Student("lisha",56)
print(a)
@dataclass(frozen=True)
class Point:
    x:float
    y:float
p=Point(1.4,4.5)  

    