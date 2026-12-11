import random

list1=[]

n=int(input("Enter list limit: "))

for i in range(n):
    num=random.randint(1,20)
    list1.append(num)

print(list1)