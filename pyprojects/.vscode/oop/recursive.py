

from tool import reduce
"""n=int(input())
def fun(n=1):
    if n<=0:
        return 
    print("this works")
    fun(n-1) 

print(fun(n))

def function(n):
    if n==4:
        return n
    else:
        return 2*function(n+1)
print(function(2))    

# *args
def fun (*args):
    return sum(args)
print(fun(5,67,3,5))

#**kwargs
def generateKwarg(**kwargs):
    for key,val in kwargs.items():
        print(key,val)

generateKwarg(q=1,w=2,e=3)        


def intro(**kwargs):
    details=[]
    for k,v in kwargs.items():
        details.append(k + ":"+ str(v))
    return  ",".join(details)

print(intro(name="Keneth",Age=12,City="new kampala"))

def add(m,n):
    return m+n

def sub(m,n):
    return m-n

funcDict={
    "add":add,
    "subtract":sub
}

print(funcDict["add"](4,5))
print(funcDict["subtract"](5,2))"""
a ="let them play"
upper=lambda x:x.upper()
print(upper(a))

numbers=range(0,20)
even=filter(lambda x: x%2==0,numbers)
print(list(even))
odd=filter(lambda x: x %2 !=0 ,numbers)
print(list(odd))


tripple=map(lambda x: pow(x,3),numbers)
print(list(tripple))

total=reduce(lambda x,y:x+y,numbers )
print(total)


# fruits=["pie","oil"]
#cap=map(str.upper,fruits)   remove white spaces str.strip
#print(list(fruits))