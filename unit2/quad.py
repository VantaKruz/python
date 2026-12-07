a=int(input("Enter x² coefficient: "))
b=int(input("Enter x coefficient: "))
c=int(input("Enter constant term: "))

d=b**2 - 4*a*c

if(d<0):
    raise ValueError("Invalid input")
    exit(0)

x1=(d-b)/2*a
x2=-((d+b)/2)

print(f"Roots of quadratic equation {a}x² + {b}x + {c} are: {x1} and {x2}")