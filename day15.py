#strings
#accesing and slicing
d  = "DATA ANALYTICS"
print(d)
print(d[:2])
print(d[-2:])
print(d[5:])
print(d[-4:])
print(d[2:8])
print(d[0:8:2])
print(d[0::2])
print(d[-1::-2])
print(d[::-1])

'''
string:
concatenation(+): joining of two strings
repitation(*): repeating a stgring multiple times
indexing: accessing individual characters using indices
slicing: extracting a part(substring) from string
membership(in,not in): checking if a substring exists within a string 
'''

a = "Data Analytics"
b = "Learning"
print(a+b)
print(a+" "+b)
print((b+" ")*3)
print("L" in b)
print("z" not in a)

#formatting strings
#formatted string is useful to write variables in curly brackets along with the string no need of again open and close
a = 5
b = 8
print("the sum of a and b is :",a+b)
print("the sum of", a ,"and" ,b, "is :",a+b)
print(f"the sum of {a} and {b} is: {a+b}")

#questions
#q1
f_name = input()
l_name = input()
print(f_name + " "+l_name)

#q2
a = int(input())
b = int(input())
print(f"The sum of {a} and {b} is: {a+b}")

#q3
name = input()
age = int(input())
percent = float(input())
print(f"name:{name} age:{age} percent:{percent:.2%}")

#q4
word = input()
print((word+" ")*5)

#q5
char = input()
num = int(input())
print((char+" ")*num)


