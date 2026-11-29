def main():
    name=input("Enter your name: ")
    print(greetings(name))



def greetings(name):
    return f"hello,{name}"
if __name__=="__main__":    
    main() 