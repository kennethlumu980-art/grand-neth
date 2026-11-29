class evens:
    def __init__(self,limit):
        self.limit=limit
        self.n=2

    def __iter__(self):
        return self
    def __next__(self):
        if self.n > self.limit:
            raise StopIteration
        x= self.n
        self.n+=2
        return x   
ecen=evens(10) 

for num in ecen:
    print(num)

li =[1,3,4,2]
it=iter(li)
while True:
    try:
        print(next(it)) 
    except StopIteration:
        print("end of iteration")
        break       