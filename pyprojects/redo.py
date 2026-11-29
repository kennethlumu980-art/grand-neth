"""import random

route=random.choice(["back end ", "front end","full stack"])
print(route)

number = random.randint(1,10)
print(number)

#.shuffle()
languages=["python", "javascript","java","c","c++"]
random.shuffle(languages)
for lang in languages:
   print(lang)
"""

"""import statistics
av=statistics.mean([100,70])
print(av)"""

#argv list of all human commands typed in before hiting enter
"""import sys

if len(sys.argv)<2:
    sys.exit("too few arguments")

for arg in sys.argv[1:]:    
    print("hello . My name is",arg)    """

# packages
#third party lib to access more files
# pip allowa us to install a lib in py
import cowsay
import sys
if len(sys.argv)==2:
    cowsay.trex("Hello, " + sys.argv[1])