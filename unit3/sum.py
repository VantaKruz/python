n=int(input("Enter a number: "))

sum=0

for x in range(1,n+1):
    sum+=x

print(f"Sum of all numbers till {n} = {sum}")