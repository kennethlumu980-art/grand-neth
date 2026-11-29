class Car:
    def __init__(self):

        self.make = "Toyota"
        self.model = "Corolla"
        self.year = 2020

car = Car()
print(car.make)
print(car.model)
print(car.year)

class Halls:
    def __init__(self,name,motto):
        self.name=name
        self.motto=motto
    def __str__(self):
        return f"{self.name} uses {self.motto}"
         
hall_1=Halls("Mitchell","RGB")
print(hall_1)
hall_2=Halls("UH","Goat landers")
print(hall_2)
hall_3=Halls("Nkrumah","Strategists") 
print(hall_3)     


# Parent Class: Animal
class Animal:
    def __init__(self, name):
        self.name = name

    def info(self):
        print("Animal name:", self.name)

# Child Class: Dog
class Dog(Animal):
    def __init__(self, name, breed):
        # Calls constructor based on MRO
        super().__init__(name)  
        self.breed = breed

    def details(self):
        print(self.name, "is a", self.breed)

d = Dog("Buddy", "Golden Retriever")
d.info()      # Parent method
d.details()   # Child method