
names=[]
with open("me.txt") as file:
    for name in file:             #for name in sorted(file):
        names.append(name)        #print(name)

for name in sorted(names):
    print("hi:", name.rstrip())        