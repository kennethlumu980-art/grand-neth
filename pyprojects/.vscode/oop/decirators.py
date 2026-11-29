"""def decorator(func):
    def wrap():
        print("b4")
        func()
        print("after")

    return wrap

@decorator
def greet():
    print("hi man")
greet()            


def checkmate(func):
    def earlier(*args,**kwargs):
        print("the game starts ")
        result=func(*args,**kwargs)
        print("game over")
        return result
    return earlier

@checkmate
def checker(a,d):
    return a+d
    print("check mate")

print(checker(3,5))        

"""

import random

while True:
    computer_guess = random.randint(1, 100)
    hint = [computer_guess - 50, computer_guess + 50]
    attempts = 0
    remaining_attempts = 7

    while remaining_attempts > 0:
        try:
            user_input = int(
                input("ENTER ANY RANDOM NUMBER FROM 1 TO 99: ")
            )
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        attempts += 1
        remaining_attempts -= 1

        if user_input < computer_guess:
            print(
                "Try a higher number. "
                f"You have {remaining_attempts} attempts left. "
                f"HINT: {hint}"
            )
        elif user_input > computer_guess:
            print(
                "Try a lower number. "
                f"You have {remaining_attempts} attempts left. "
                f"HINT: {hint}"
            )
        elif user_input == computer_guess:
            print(
                f"Congratulations! You guessed it in {attempts} attempts."
            )
            break
    else:
        print(f"Game over. The number was {computer_guess}.")

    again =input("do you wanna know more of your limits:(y/n):").strip().lower()
    if again!="y":
        print("hoping to c you soon")
        break
     
               
     
     
    