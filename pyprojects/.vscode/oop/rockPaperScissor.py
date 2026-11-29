
import random
#welcome to the rock paper scissor game
while True:
      print("==========WELCOME TO ROCK PAPER SCISSOR GAME !!!(^_^)==========")
      print("HERE ARE THE RULES PLEASE FOLLOW CAREFULLY")
      print("ROCK  vs  PAPER ===> PAPER wins")
      print("ROCK  vs  SCISSORS==>  ROCK wins ")
      print("PAPER vs  SCISSORS==>  SCISSORS wins ")

      choices = {
            "1": "scissors",
            "2": "rock",
            "3": "paper"
      }

      userNum = input("choose one of these :1 or 2 or 3:").strip()
      userChoice = choices.get(userNum)
      if userChoice is None:
            print("usage: CHOOSE 1,2,3")
            continue

      computerNumber = random.choice(list(choices))
      computerChoice = choices[computerNumber]
      print(computerChoice, "vs", userChoice)

      #deciding the winner
      if computerChoice == userChoice:
            print("its a tie ==")
      elif (
            (userChoice == "rock" and computerChoice == "scissors") or
            (userChoice == "paper" and computerChoice == "rock") or
            (userChoice == "scissors" and computerChoice == "paper")
      ):
            print("(*_^) you won (*_^)" )
      else:
            print("OOPS!! you lost to the computer (*..*)")

      #REPLAY
      while True:
            ans = input("\nDo you want to play again? (Y/N): ").lower()
            if ans in ['y', 'n']:
                  break
            print("Please enter Y or N.")

      if ans == 'n':
            break

      print()

print("\nThanks for playing!")