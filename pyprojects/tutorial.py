"""def is_similar(text):
    text=text.lower()
    left=0
    right=len(text)-1

    while left<right:
        if text[left]!=text[right]:
            return False
        left+=1
        right-=1
    return True

print(is_similar("kennek") )       
print(is_similar("tom"))

def is_password(password):
    while len(password)>=8:
        for digit in password:
            if password[digit]==digit.upperCase() and password[digit]==digit.int():
                return True
    return False        

print(is_password("Python123"))

def password(pasword):
    if len(pasword)<8:
        return False

    has_upper=False
    has_digit=False

    for char in pasword:
        if char.isupper():
            has_upper=True
        if char.isdigit():
            has_digit=True

    return has_digit and has_upper

print(password("Kebbthththt123"))    
print(password("Python123"))     

def generateTri(n):
    for i in range(1,n+1):
        for j in range(1, i+1):
            print(j,end="")
        print()    

print(generateTri(6))      

def digCounter(n):
    n =abs(n)
    if n==0:
        return 1
    counter=0
    while n>0:
        counter+=1
        n//=10
    return counter

print(digCounter(45656565))        """

import random
def checkGueses(secret,guesses):
    
    
        if secret > guesses:
            return "low"
        if(secret<guesses):
            return "Too high"
        return "corrrect!"
secret= random.randint(0,11)

while True:
        try:
            guesses=int(input("guess any number from 1 to 10 "))
        except ValueError:
            print("this must be a number between 1 to 10")  
            result =checkGueses(secret,guesses)
            print(result)
            if result=="correct!":
                break

"""def randomChecker(secret,guesses):
      attempts=0
      for g in guesses:
            attempts+=1
            if g==secret:
                print("correct!")
                return attempts
            elif g>secret:
                  print("too high")
            else:
                  print("too low")
            return -1
print(randomChecker(45, [2,4,5,67,45]))                  




"""