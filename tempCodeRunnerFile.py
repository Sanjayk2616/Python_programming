u = int(input())
bill = 0
if u >= 100:
    bill = u*2
elif u > 100 and u <= 200:
    bill = 100*2 + (u-100)*3
elif u > 200 and u <= 400:
    bill = 100*2 + 100*3 + (u-200)*5
else :
    bill = 100*2 + 100*3 + 200*5 + (u-400)*7
if bill > 2000:
    bill += bill*0.10
    print("final bill:",bill)
else:
    print(bill) 