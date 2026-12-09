n = int(input())
for i in range(2,n):
    if n%i == 0:
        print("not a prime")
        break
else:
    print("it is prime")  

#wap to find the count of vowels in the string
s = input()
count = 0
for i in s:
    if i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u' :  #if i in "aeiouAEIOU":
        count += 1
print(count)

#wap to find the number of consonants in the given string
s = input()
count = 0
for i in s:
    if i not in "aeiouAEIOU": 
        count += 1
print(count)

#find the sum of elements in list
l = {1,2,3,4,5,6}
sum = 0
for i in l:
    sum += i
print(sum)

#find the count of numbers in a given list,set
l = list(map(int,input().split()))
count = 0
for i in l:
    count += 1
print(count)

s = set(map(int,input().split()))
count = 0
for i in l:
      count += 1
print(count)

#find the no.of even numbers in a given list
l = list(map(int,input().split()))
count = 0
t = 0
for i in l:
    t = i
    if t%2 == 0:
      count += 1
print(count)

s = set(map(int,input().split()))
count = 0
t = 0
for i in l:
    t = i
    if t%2 == 0:
      count += 1
print(count)

#find the no.of digits in given number
n= int(input())
count=0
a = str(n)
l = len(a)
for i in range(1,l+1):
    n %= 10
    count+=1
print(count)



