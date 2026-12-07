n=int(input("Enter total number of cards: "))

sum=(n*(n+1))/2

print("Enter sequence of cards after one card is lost: ")
newSum=0
for x in range(1, n):
    num=int(input(f"card {x}: "))
    newSum+=num

missing=sum-newSum

print(f"Missing card number is: {missing}")