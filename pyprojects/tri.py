"""def main():
   x=getInt()
   print(f" x is {x}")

def getInt():
    while True:
        try:
             return  int(input(".....:"))
        except ValueError:
              pass
         
               

     
main()  
"""
def classify_Numbers(numbers):
    
    is_positive=0
    is_negative=0
    is_zero=0

    
    for i in numbers:
            if (i>0):
                is_positive+=1
            
            elif i<0:
                    is_negative+=1
            else:
                 is_zero+=1        

    return is_zero,is_negative,is_positive
   
         
print(classify_Numbers([5,-2,8,-7,3]))        