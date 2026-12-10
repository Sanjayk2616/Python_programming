'''
    Flow Control
    1)Conditional Statements:-
     if
     if-else
     if-elif-else
     nested if-else
    2)Transfer Statements
     break
     continue
     pass
    3)Iterative Statements
     for 
     while
    Conditional Statements:-
    A conditional statement allows a program to make decisions based on a condition
    Indentation (:)
    It refers to a block of code  by using tab space .
    if :- it executes code only when the condition is true
    syntax: if condition:
                statement
    if - else : we  use if-else when there are two possible outcomes
    syntax: if condition:
                statement
            else:
                statement
    if-elif-else : use this when there are multiple conditions
    syntax: if condition:
                statement
            elif:
                statement
            elif:
                statement
            else:
                statement


'''
#eligible to vote or not:
age = int(input())
if age > 18:
    print("you can vote",age)
elif age < 18 and age > 1:
    print("Try again")
else:
    print("you can't")

#checking number is even or not
n = int(input())
if n%2 == 0:
    print("it is even")
else:
    print("it is odd")

marks = int(input())
if marks >35:
    print("pass")
else:
    print("fail")

#checking type of number
x = int(input())
if x < 0:
    print("Negative")
elif x == 0:
    print("zero")
else:
    print("Positive")

#
n = int(input())
if n%2 == 0 and n%3==0:
    print("yes")
else:
    print("no")

#check the number is  divisible by 3 and 9 or 6
n = int(input())
if (n%3 == 0 and n%9 == 0) or n%6 ==0:
    print("yes")
else: 
    print("no")

#wap to check the number > 1000 , less than 1500
n = int(input())
if n > 1000 and n < 1500:
    print("yes")
else:
    print("no")

#find greatest among three numbers
a = int(input())
b = int(input())
c = int(input())
if a > b and a > c:
    print(" a is greatest")
elif b > c and b > a:
    print("b is greatest")
else:
    print("c is greatest")

#display grade
marks = int(input())
if marks > 90:
    print("Grade:A")
elif marks > 75:
    print("Grade:B")
elif marks > 50:
    print("Grade:C")
else:
    print("Fail")



