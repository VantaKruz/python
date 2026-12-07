string=input("Enter a string: ")
stringnew=""
count=1
for x in string:
    if(count%3==0):
        pass
    else:
        stringnew+=x
    count+=1
print(f"After removing indices divisible by 3: {stringnew}")