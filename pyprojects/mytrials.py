"""#random
import random as rand
# statistics
import statistics as stat

cards=(["mbwa","ddayi","kitiiyo"])
rand.shuffle(cards)
#reshuffle reorders a given list 

for card in cards:
    print(card)

colors=(["blue","black","yellow","orange"])
rand.shuffle(colors)
for color in colors:
    print(color)

#if i want print one color at a time then i use a diffenrent miodule called "choices " for list of str but is the list is for numbers then i use a randint

teams=rand.choices(["ARSENAL","LIVERPOOL","MANCITY","TOTTENHAM"])
for team in teams:
     print(team )

AVmark=stat.mean([12,34,56,67,45,87,93,59])
round(AVmark)
print(AVmark)"""

import sys
import cowsay
import json
# this enab;es us to interact with the terminal

"""while True:
   if len(sys.argv)>2:
    sys.exit("you have entered many arguments than required")
    
   elif len(sys.argv)<2:
    sys.exit("add more aerguments please")    
    
   else: 
     
     print("Hello My name is  ",sys.argv[1])
     break

from datetime import date
import csv
print((date(2026,12,20)-date.today()).days)

#data = json.loads('{"name":"kenneth","year",2}') 
#print(data["name"])
with open ("AI.csv") as f:
    for row in csv.DictReader(f):
        print(row["name"], row["mark"])"""

# for 5 students claiming who to start a presentation firs

