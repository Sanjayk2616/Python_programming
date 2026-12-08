'''
for loop
it is a numerical loop which is used when you know the no.of iterations oreviously.
It follows sss -> start stop step
Used in two ways
1) for i in range : for numericals and intervals
2)for i in : used in iteration throw the elements of string,list,tuple,set
'''
#numbers 1-9
for i in range(1,10,1):
    print(i)

#numbers 1-10
for i in range(1,11,1):
    print(i)

#even in 1-10
for i in range(2,11,2):  
    print(i)

#odd in 1-10
for i in range(1,10,2): 
    print(i) 

#numbers form 90-110
for i in range(90,111,1):      
    print(i) 

#print num 11-20
for i in range(11,21):
   print(i*2)

#write a program to print the cubes of a numbers from 1 to n
n = int(input())
for i in range(1,n+1,1):
    print(i**3)

#sum of n numbers
n = int(input())
sum = 0
for i in range(1,n+1):
    sum += i
print(sum) 

#factorial of n
n = int(input())
factorial = 1
for i in range(1,n+1):
    factorial *= i
print(factorial) 

#take a list of 1 to 5 and print the numbers
l = [1,2,3,4,5]
for i in l:
    print(i)

#print list dynamically
l = list(map(int,input().split()))
i = 0
for i in l:
    print(i)
    i += 1

#sum of n odd numbers
n = int(input())
sum = 0
for i in range(1,n+1,2):
    sum += i
print(sum)

#sum of n even numbers
n = int(input())
sum = 0
for i in range(2,n+1,2):
    sum += i
print(sum)

#product of n numbers
n = int(input())
product = 1
for i in range(1,n+1,1):
    product *= i
print(product)

#sum of squares of n numbers
n = int(input())
sum = 0
for i in range(1,n+1):
    sum += (i**2)
print(sum)

#multiplication table of user entered number
n = int(input())
for i in range(1,11):
    print(i,"x",n,"=",n*i)

#average of n numbers
n = int(input())
sum = 0
for i in range(1,n+1):
    sum += i
print(sum//n) 

#sum of numbers divisible by 5
sum = 0
for i in range(5,101,5):
    sum += i
print(sum)
    