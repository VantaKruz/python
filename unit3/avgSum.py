n=int(input("Enter limit of loop: "))

sum=0

for x in range(1,n+1):
    sum+=x

avg=sum/n

print(f"Sum of numbers: {avg}")