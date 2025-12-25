actualcost=int(input("enter the actual cost"))
salescost=int(input("enter the sales cost"))
if (salescost>actualcost):
    amount=salescost-actualcost
    print("profit amount",amount)
else:
    print("no profit")