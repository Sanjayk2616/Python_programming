
#remove the duplicate elements from the list 
list1 = [1,3,3,4,8,9,0,2,6,9,0,4]
l = []
for i in list1:
    if list1.count(i) == 1:
        l.append(i)
print(l)


#take an integers list check whether 9 is present in the list or not
integers = [1,3,3,4,8,9,0,2,6,9,0,4]
for i in integers:
    if i == 9:
        print("9 is present")
        break
    else:
        print('not present')


#take a list print the frequency of each element in the list
k = [1,3,3,4,8,9,9,9,9,0,2,6,9,0,4]
for i in k:
 print(k.count(i))

#create a list of integers print the sum of square and cube of every number in another list
l = list(map(int,input().split()))
k = []
for i in l:
    i = (i**2) + (i**3)
    k.append(i)
print(k)

#q3
s = 'sanjay'
print(s[0],s[-1])

#q4
s = input()
l = len(s)
p = ''
for i in range(l-1,-1,-1):
    p += s[i]
print(p)

#q5
s = input()
print(s.upper())
print(s.lower())

#q6
s = input()
count = 0
for i in s:
    if i in 'aeiouAEIOU':
        count += 1
print(count)

#q7
s = input()
print(s.count(" "))

#q8
s = input()
count = 0
for i in s:
    if i in '0123456789':
        count += 1
print(count)

#q9
s = input()
l = len(s)
p = ''
for i in range(l-1,-1,-1):
    p += s[i]
if s == p:
    print('it is a palindrome')
else:
    print("it is not")

#q10
s = input()
for i in s:
    print(i,s.count(i))

#q11
s = input()
s.strip()
p = ''
for i in s:
    if i != " ":
        p += i
print(p)

#q12
s = input()
l = s.split()
print(len(l))

#q13
s = input()
for i in s:
    print(i,count(i))

#q14
s = input()
l = s.split()
for i in l:
    max = ''
    if len(i) >= len(max):
        max = i
print(max)