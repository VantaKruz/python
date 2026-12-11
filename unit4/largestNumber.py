list1=[]

n=int(input("Enter list limit: "))

for i in range(n):
    num=int(input(f"Enter {i+1} number: "))
    list1.append(num)

print(f"Max number in list is: {max(list1)}")