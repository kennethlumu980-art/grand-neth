
import math as m
def getNumbers():
    while True:
     try:

        number1= int(input("enter the first number here:...."))
        number2= int(input("enter the last number here:...."))
        return number1,number2
        
        

     except ValueError:
        print("For help enter a correct sign , for the numbers it should be indeed a number ")
    
  
        
          

def sum(number1,number2):
        
        return number1 +number2
    


def subtract(number1,number2):

    return number1 - number2     

     

def multiply(number1,number2):
     return m.ceil(number1*number2)   


def divide(number1,number2):
     if number2 ==0:
               print("Math Error")
     else:
               return m.ceil( number1 / number2  )   
      
def main():
    operations={
        "sum":sum,
        "sub":subtract,
        "multi":multiply,
        "div":divide,  
     }
    while True:
         number1, number2 = getNumbers()
         choice = input("Choose:sum || sub || multi || div:").strip().lower()
         if choice in operations:
              print("Result:", operations[choice](number1,number2))
         else:
              print("Invalid choice.")     
         if input("want to try again? (1 for yes):").strip() !="1"  :
              break
main()            
         


