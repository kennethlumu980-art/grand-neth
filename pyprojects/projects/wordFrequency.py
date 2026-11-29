#read the most common words in a text file
import sys
import re
from collections import Counter
if len(sys.argv)!=2:
    sys.exit("Usage: python words.py FILE")

with open(sys.argv[1]) as file:
    text=file.read().lower()        

words = re.findall(r"[a-z']+", text)
for word,count in Counter(words).most_common(5):
    print(f"{word}:{count}")