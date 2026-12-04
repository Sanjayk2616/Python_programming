# nested - if:- A condition inside another condition
#     ex:- if condition:
#             if condition:
#                print("")

marks = int(input())
if marks >= 75:
    if marks >=90 and marks <= 100:
        print("A")
    elif marks >= 75 and marks < 90:
        print("B")
    else:
        print("C")
else:
    print("Invalid")


# marks = int(input())
# if marks >= 50 and marks <= 100:
#     if marks >=90 :
#         print("A")
#     elif marks >= 75:
#         print("B")
#     else:
#       print("C")
# else:
#    print("Invalid")

#check year is leap year or not??
year = int(input())
if year % 4 == 0:
    print("year is leap year")
elif (year % 400 == 0 and year % 100 != 0):
    print("it is leap year")
else:
    print("it is not") 

#display day based on day number
day_n = int(input())
if day_n <= 7:
    if day_n == 1:
        print("Sunday")
    elif day_n == 2:
        print("monday")
    elif day_n == 3:
        print("tuesday")
    elif day_n == 4:
        print("wednesday")
    elif day_n == 5:
        print("thursday")
    elif day_n == 6:
        print("friday")
    else:
        print("saturday")
else:
    print("not valid")

#wap to create a simple calculator for addition,subtraction,multiplication,division
x = float(input())
y = float(input())
op = input()
if op == "+":
     print(x + y)
elif op == "-":
    print("x - y")
elif op == "*":
    print(x * y)
elif op == "/":
    print(x / y)
else:
    print("enter operation")

# calculate electricity charges
units = int(input())
if units <= 100 and units > 0:
    price = units * 2
    print(price)
elif units >= 101 and units <=200:
    price = units * 3
    print(price)
elif units > 200:
    price = units * 4
    print(price)
else:
    print("invalid")


    

        

