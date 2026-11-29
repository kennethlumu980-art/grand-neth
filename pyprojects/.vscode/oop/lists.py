def getRange():
    elements=int(input("enter the number of elements u wan your list to have:"))
    return elements



def even():
    elements=getRange()
    evenNumbers=[ n for n in range(elements) if n%2==0]
    
    
    return evenNumbers


def odd():
    elements=getRange()
    Oddnumbers=[n for n in range(elements) if n%2 !=0]
    return Oddnumbers


def option():
    choice=input("enter odd for odd list and even for even list:").strip().lower()
    d={
        "odd":odd,
        "even":even
    }
    func = d.get(choice)
    if func:
        return func()
    print("invalid")
print(option())    