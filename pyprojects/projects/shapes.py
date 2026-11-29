import math as mtc

def main():
    r=int(input("Enter the radius of the circle: "))
    print("Area of the circle is: ", areaOfCircle(r))

    l= int(input("Enter the length of the rectangle: "))
    b= int(input("Enter the breadth of the rectangle: "))
    print("Area of the rectangle is: ", areaOfRectangle(l, b))

def areaOfCircle(r=1):

    if r < 0:
        raise ValueError("Radius cannot be negative")
    else:
         return mtc.pi * r ** 2



def areaOfRectangle(l=1, b=1):
    if l < 0 or b < 0:
        raise ValueError("Length and breadth cannot be negative")
    else:
        return l * b    


if __name__ == "__main__":
    main()