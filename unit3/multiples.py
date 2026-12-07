n=int(input("Enter number: "))
print("Multiples of number are: ")
for x in range(1,n+1):
    if(n%x==0):
        print(x,end=" ")