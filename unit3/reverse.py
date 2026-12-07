n=int(input("Enter number: "))
print("Number in reverse: ",end="")

temp=0
while(n!=0):
    temp=n%10
    print(temp,end="")
    n//=10
