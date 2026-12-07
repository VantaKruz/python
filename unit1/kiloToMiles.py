print("Enter K to convert miles to Kilometres")
ch=input(("Enter M to conver kilometres to Miles: "))

match ch:
    case "K"|"k":
        dist=int(input("Enter distance in miles: "))
        newDist=dist*1.609
        print(f"Distance in kilometres: {newDist}")
    case "M"|"m":
        dist=int(input("Enter distance in kilometres: "))
        newDist=dist/1.609
        print(f"Distance in miles: {newDist}")