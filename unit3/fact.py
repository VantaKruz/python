n=int(input("Enter number: "))
if(n<0):
    raise ValueError("Invalid input")
fact=1
for x in range(1,n+1):
    fact*=x
print(f"Factorial of number is: {fact}")