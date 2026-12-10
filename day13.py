"""
    While loops:
    While loop executes until the condition fails.
    It is used to repeat the task as long as the condition true
    while condition:
        statement
    we should pass start , increment , condition to the loop
"""

#print 1 to 5 numbers
i = 1
while i <= 5:
    print(i)
    i += 1

#5 t0 1 numbers
i = 5
while i <= 5 and i > 0 :
    print(i)
    i -= 1

#print 20 to 40 even numbers
i = 20
while i <= 40:
    print(i)
    i += 2

#print 60 to 40 odd numbers
i = 59
while i >= 40:
    print(i)
    i -= 2

#take the user name and password from the user allow the gmail login if both are correct , deny if not
user_name = "sanjay"
password = "1212sk"
name = input()
pass_w = input()
if name == user_name and password == pass_w:
    print("login succesful")
else:
    print("login failed")

user_name = "sanjay"
password = "1212sk"
name = input()
pass_w = input()
if name == user_name :
    if pass_w == password:
        print("login succesful") 
    else:
        print("invalid password")    
elif name != user_name and pass_w != password:
    print("invalid username")
else:
    print("login failed")


user_name = "sanjay"
password = "1212sk"
while True:
    name = input("enter name: ")
    pass_w = input("enter password: ")
    if name == user_name :
        if pass_w == password:
            print("login succesful") 
            break
        else:
            print("invalid password")    
    elif name != user_name and pass_w != password:
        print("login failed")
    else:
        print("invalid username")

#atm pin verification
pin = 1234
i = 1
while i <= 3:
    p = int(input("Enter your pin:- "))
    if p == pin:
        print("Acess Granted")
        break
    else:
        print("Invalid pin")
    i += 1
else:
    print("Blocked")

#mobile phone unlock
passw = "sk23"
i = 1
while i <= 5:
    p = input("Enter your password:- ")
    if p == passw:
        print("Phone Unlocked")
        break
    else:
        print("Phone locked")
    i += 1

#shopping bill
bill = 0
while True:
    p_price = int(input())
    if p_price != 0:
        bill += p_price
    else:
        break
print(bill)
        
#simple calculator
a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))
op = input("Enter operator: ")
while True:
    if op == '+':
        print(a,'+',b,'=',a+b)
        break
    elif op == '-':
            print(a,'-',b,'=',a-b)
            break
    elif op == '*' and a!=0 and b!=0:
            print(a,'*',b,'=',a*b)
            break
    elif op == '/' and a!=0 and b!=0:
            print(a,'/',b,'=',a/b)
            break
    else:
        print("Enter proper values")
        break 






