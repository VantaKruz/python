n=int(input("Enter a limit of number: "))

prev=0
curr=1
print("0", end=" ")
for x in range(1,n+1):
    next=prev+curr
    print(next,end=" ")
    prev=curr
    curr=next