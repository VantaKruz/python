list1=[]
list2=[]
n=int(input("Enter list limit: "))

for i in range(n):
    num=int(input(f"Enter number {i+1}: "))
    list1.append(num)
max1=max(list1)
for i in range(n):
    if(list1[i]!=max1):
        list2.append(list1[i])

print(f"Second largest number is: {max(list2)}")