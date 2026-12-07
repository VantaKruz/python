n=int(input("Enter a number: "))

isPrime=True

for x in range(2,n):
    if(n%2==0):
        isPrime=False

if(isPrime):
    print("Number is prime")
else:
    print("Number is not prime")