items=[]
prices=[]
while True:
    name= input("enter the commodity name or done:")
    if name=="":
        raise TypeError("this cant be empty")
    if name.lower()=="done":
        break
    price=int(input("enter price of the commodity:"))
    items.append(name)
    prices.append(price)
print("-----RECEIPT-----")
for i in range(len(items)):
    print(f"{i+1}.{items[i]:<10}----------{prices[i]:>8.2f}")

print(f"Total:{sum(prices):.2f}")
top=prices.index(max(prices))
print("Most expensive:",items[top])