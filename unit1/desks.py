class1=int(input("Enter students in class 1: "))
if class1%2!=0:
    class1+=1
class2=int(input("Enter students in class 2: "))
if class2%2!=0:
    class2+=1
class3=int(input("Enter students in class 3: "))
if class3%2!=0:
    class3+=1

desks1=class1/2
desks2=class2/2
desks3=class3/2

print(f"Desks required for class 1: {desks1}, Desks required for class 2: {desks2}, Desks required for class 3: {desks3}")
print(f"Total desks required: {desks1+desks2+desks3}")