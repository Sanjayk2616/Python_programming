#check a number is perfect or not
n = int(input("Enter Your Number: "))
sum = 0
for i in range(1,n):
    if n%i == 0:
        sum += i
if sum == n:
    print("It is a Perfect Number")
else:
    print("It is not a Perfect Number")
#find the second highest element in the given list
l = list(map(int,input().split()))
l.sort()
s = list(set(l))
print(s[-2])

# wap to count the number of digits in a given number
# using sort method
k = int(input())
s = str(k)
print(int(len(s)))
# using for loop
count = 0
for i in range(1,len(s)+1):
    if k%10 != 0:
        count += 1
print(count) 

#armstrong number
n = int(input())
sum = 0
a = str(n)
l = len(a)
for i in a:
    sum += int(i)**l
if sum == n:
    print("it is armstrong number")
else:
    print("it is not a armstrong number")

# current bill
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
    
# wap to check a number is perfect square or not 014659
n = int(input())
s = n%10
if str(s) in '014569':
    print("It is a perfect number")
else:
    print("It is not perfect")

# wap to check the number is strong number or not
n = int(input())

# wap to check the number is automorphic number or not