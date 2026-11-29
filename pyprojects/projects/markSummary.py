import sys
import statistics as s

args = sys.argv[1:]
if not args:
    sys.exit("enter marks after file name")

try:
    marks = [float(a) for a in args]
except ValueError:
    sys.exit("Each entry must be a number.")

if len(marks) == 1:
    print("Mean:", marks[0])
    print("Median:", marks[0])
    print("Standard Deviation:", 0)
else:
    print("Mean:", s.mean(marks))
    print("Median:", s.median(marks))
    print("Standard Deviation:", round(s.stdev(marks),2))


