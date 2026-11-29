import csv
from collections import defaultdict
totals= defaultdict(float)
with open("sales.csv","r") as file:
    for row in csv.DictReader(file):
        totals[row["item"]]+=float(row["amount"])
for product,total in sorted(totals.items(),key=lambda item:item[1],reverse=True):
    print(f"{product}:{total:,.2f}")        