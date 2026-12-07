x1=int(input("Enter x coords of 1st point: "))
y1=int(input("Enter y coords of 1st point: "))

x2=int(input("Enter x coords of 2nd point: "))
y2=int(input("Enter y coords of 2nd point: "))

x3=int(input("Enter x coords of 3rd point: "))
y3=int(input("Enter y coords of 3rd point: "))

if(x1==x2):
    x4=x3
elif(x1==x3):
    x4=x2
else:
    raise ValueError("INVALID INPUT")

if(y1==y2):
    y4=y3
elif(y1==y3):
    y4=y2
else:
    raise ValueError("INVALID INPUT")

print(f"Coordinates of 4th point are:({x4},{y4}) ")