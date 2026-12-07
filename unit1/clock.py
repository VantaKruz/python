hrs=int(input("Enter hour number: "))
if(hrs>12):
    hrs-=12
minute=int(input("Enter minute number: "))
second=int(input("Enter second number: "))

angle=(hrs*30)+(minute/12)+(second/(12*360))

print(f"Angle of hour hand from 12 o'clock: {angle}")