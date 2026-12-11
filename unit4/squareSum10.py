n=int(input("Enter limit: "))

for i in range(1,n+1):
    sum=0
    temp=0
    num=i**2
    while(num!=0):
        temp=num%10
        sum+=temp
        num//=10
    if(sum<10):
        print(i**2)