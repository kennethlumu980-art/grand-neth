tasks=[]

def showTasks():
    if len(tasks)==0:
        print("no task found")
    else:
        for i in range(len(tasks)):
            print(f"{i+1}.{tasks[i]}")    


while True:
    print("\n1) Add 2) View  3)Remove  4)Quit")   
    choice=input("Choose:")
    if choice=="1":
        tasks.append(input("New Task:"))
    elif choice=="2":
        showTasks()
    elif choice=="3":
        showTasks()
        num=int(input("enter the task number you want to remove:"))
        if 1<=num<=len(tasks):
            removed=tasks.pop(num-1)
            print("Removed:", removed)
        else:
            print("invalid number")
    elif choice=="4":
        print("Good bye")
    else:
        print("choose from 1 to 4")                