"""import csv

name = input("Name: ")
with open("me.csv", "a") as file:
    file.write(f"{name}\n")

with open("me.csv") as file:
    for line in sorted(file):
        print(f"hello , {line.rstrip()}")  """

"""import sys

count=0

try:
    with open(sys.argv[1]) as file:
        for line in file:
            if line.strip():
                count+=1
    print(count)

except IndexError:
    sys.exit("usage: python count.py file")
except FileNotFoundError:
    sys.exit("file is not found ")        """

import sys
counter=0

try:
    with open(sys.argv[1]) as file:
        for line in file:
            if line.strip():
                counter+=1
    print(counter)  

except IndexError:
    sys.exit("try again following this creteria: python counter.py file")
except FileNotFoundError:
    sys.exit("file doesnot exist")                  