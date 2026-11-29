from collections import Counter
import random
import sys
import statistics as stat
students=["ken","marvin","marl","lelly"]
print("Presentor:" , random.choice(students))
rolls=Counter(random.randint(1,6) + random.randint(1,6) for _ in range(1000))
for total in sorted(rolls):
    print(total, "#"*(rolls[total]//10))



marks=[23,45,67,78,34,56,68,34,76,45,59,98,57,75,46,54]
print("Mean:",round(stat.mean(marks),2))
print("Median:", stat.median(marks))
print("Mode:", stat.mode(marks))
print("Std Deviation:", round(stat.stdev(marks),2))
print("highest:", max(marks), "lowest:",min(marks))

if len(sys.argv)<2:
    sys.exit("Usage: py name.py 2 4 5")
try:
    numbers=[float(arg) for arg in sys.argv[1:]]
except ValueError:
    sys.exit("all arguments must be numbers")        
print("Sum:", sum(numbers))
print("Average:", round(stat.mean(numbers),2))