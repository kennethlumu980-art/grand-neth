import csv

item=input("Item: ")
amount=int(input("Amount: "))
number=int(input("Number: "))
with open("expenses.csv", "a",newline="") as file:
    csv.writer(file).writerow([item, amount, number])

total=0
with open("expenses.csv") as file:
    for item, amount, number in csv.reader(file):
        total+=float(amount) * int(number)
print(f"Total expenses: {total:,}")