#input & output

#list
l = list(input().split())
print(l)
#list with int & float
l1 = list(map(int,input().split()))
l2 = list(map(float,input().split()))
print(l1)
print(l2)

#tuple
t = tuple(input().split(','))
print(t)
#tuple with int & float
t1 = tuple(map(int,input().split(',')))
t2 = tuple(map(float,input().split(',')))
print(t1)
print(t2)

#set
s = set(input().split(','))
print(s)
#set with int & float
s1 = set(map(int,input("Enter your input: ").split(',')))
s2 = set(map(float,input().split(',')))
print(s1)
print(s2)

#dictionary(dict)
# eval
# eval is the method mandotary to take all the type of inputs from the user in the dynamic format
a = eval(input())
print(a)
print(type(a))

#questions
#q1
name = input()
print(name)
print(type(name))

#q2
age = int(input())
print(age)
print(type(age))

#q3
product_price = int(input())
print(product_price)
print(type(product_price))

#q4
marks = list(map(float,input().split()))
print(marks)
print(type(marks))

#q5
city = tuple(input().split())
print(city)
print(type(city))

#q6
numbers = set(map(int,input().split()))
print(numbers)
print(type(numbers))

#q7
details = eval(input())
print(details)
print(type(details))

#q8
a = eval(input())
print(a)
print(type(a))

#q9
b = eval(input())
print(b)
print(type(b))

#q10
c = eval(input())
print(c)
print(type(c))
