'''
Functions:
A function is a reusable block of code that performs a specific task

Advantages:
code reusability
better code organization
reduces code duplication
easier debugging
easier maintainence
improves readability
makes program modular

Types of functions:
1)Pre-defined/Built-in functions
  Ex:- len(),min(),max(),sort(),print(),count()

2)User defined functions
  A function is created by user are called user defined functions
  def function_name():
      statements
  function_name()

  creating function:
    1)while creating a function use the keyword def followed by function name and parameters
    2)parameter is a variable which is used in declaring/creating the function

  Types of creating a function
    1)with parameter and without return
    2)without parameter and with return
    3)with parameter and with return
    4)without parameter and without return

  calling a function:
    1)while calling the function need function name and arguments
    2)argument is a value which is passed while calling a function
    3)will get output only after calling the function

  def greet(name):
    print("Welcome ",name)
  greet("a")

  
3)Lambda functions



'''
#name function
def greet(name):
    print("Welcome",name)
greet("Sanjay")
greet("abc")

#details function
def details(name,marks,course):
    print(f'Name:{name} , Marks:{marks} , Course:{course}')
details("Sanjay",98,"CSE")

#with parameter and without return
def greet(name):
    print("Welcome",name)
greet('Sanjay')

#without parameter and with return
def greet():
    return "Welcome"
greet()

#with parameter and with return
def greet(name):
    return "welcome"
x = greet('a')
print(x)

#without parameter and without return
def greet():
    print("welcome")
greet()

# create a function which returns all the arithematic operators result in 4 ways 
