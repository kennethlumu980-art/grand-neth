
def getNumAndLimit():
      number = int(input("enter any number :"))
      limit = int(input("enter limit:"))
      for n in range(1, limit + 1):
            print(f"{number} * {n} = {n * number}")


while True:
      getNumAndLimit()
      while True:
            ans = input("\nDo you want to play again? (Y/N): ").lower()
            if ans in ["y", "n"]:
                  break
            print("Please enter Y or N.")

      if ans == "n":
            break

      print()
      
      