import os
import json
import math
#this project lets the user add an expense (name and amount) each run ,save it to a file and print the total total expenses and the list of expenses

FILE = "expenses.json" # this variable handles the file name

def load(): # this reads the expenses.json file if it exists 
    data = []
    if os.path.exists(FILE):
        try:
            with open(FILE,encoding="utf-8-sig") as f:
                data= json.load(f)
        except json.JSONDecodeError:
            print(f"Warning:{FILE} is corrupted.Backing it up as {FILE}.bak")
            os.replace(FILE,FILE+".bak")
            return []    
    return data if isinstance(data,list) else []

def save(items): # this saves the expenses to the expenses.json file
    with open(FILE, "w",encoding="utf-8") as f:
        json.dump(items, f , indent=2)
def main():        
    expenses=load() # this loads the expenses from the expenses.json file
    try:
        name=input("Enter the name of the expense: ").strip() # this asks the user for the name of the expense
        amount=float(input("Enter the amount of the expense: "))
    except (ValueError) as e:
        raise SystemExit(f"Invalid expense amount: {e}")
    
    if amount <= 0 or not math.isfinite(amount):
        raise SystemExit("amount cannot be a negative and name must be a str")
    expenses.append({"name": name, "amount": amount}) # this adds the expense to the expenses list
    save(expenses) # this saves the expenses to the expenses.json file

    for e in expenses: # this prints the list of expenses
        print(f"{e['name']}: ${e['amount']:.2f}")
    print(f"Total expenses: ${sum(e['amount'] for e in expenses):.2f}") # this prints the total expenses

if __name__=="__main__":
    main()    
