hi=int(input("Enter inital hour: "))
mi=int(input("Enter inital minute: "))
si=int(input("Enter inital second: "))

hf=int(input("Enter final hour: "))
mf=int(input("Enter final minute: "))
sf=int(input("Enter final second: "))

sec=(hf-hi)*3600 + (mf-mi)*60 + (sf-si)

print(f"Second difference is {sec}")