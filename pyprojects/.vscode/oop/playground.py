from collections import Counter , deque , OrderedDict
import heapq
li =[1,2,3,4,5,4,3,3,4,3,3,3,3]
count=Counter(li)
print(count)
l=[1,3,5,7,5]
(heapq.heapify(l))
print("heap queue:", l)
d=deque(l)
print(d)
#from collections import OrderedDict

od = OrderedDict()
od['apple'] = 1
od['banana'] = 2
od['cherry'] = 3

print(list(od.items()))

od.move_to_end("apple")
print(od)
