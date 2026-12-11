list1=[]
odd=[]
even=[]
n=int(input("Enter list limit: "))

for i in range(n):
    num=int(input(f"Enter number {i+1}: "))
    list1.append(num)

for i in range(n):
    if(list1[i]%2==0):
        even.append(list1[i])
    else:
        odd.append(list1[i])

print(f"Even numbers: {even}")
print(f"Odd numbers: {odd}")