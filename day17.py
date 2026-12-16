'''
list:
1)it is defined in square brackets([])
2)it is mutable
3)it is ordered
4)it accepts duplicate values
5)it follows indexing
6)hetrogenous - different datatype can be stored
7)dynamic - we increase or decrease the size
8)nested - a list contains another list  
'''

l = ['hi',2,2.5,2,3,4,5,6,7,8,9]
print(l)
print(l[-2:])
print(l[-3:])
print(l[2:-2])
print(l[3:])
print(l[0::2])
print(l[::-1])

#sort
l = [9,3,7,1,4,4,0,6,5]
l.sort()
print(l)
l.reverse()
print(l)
print(len[l])
print(l.count(4))
print(l.index(7))

#adding methods
l = [1,2,3,4,5,6]
l.append(7)
print(l)
l.insert(1,2)
print(l)
l.extend([8,9,10])
print(l) 

##removing methods
l = [9,3,7,1,4,4,0,6,5]
l.pop(4)
print(l)
l.remove(9)
print(l)
l.clear()
print(l)  
del l[1:6]
print(l)

#programs of string and list
#find the string is palindrome or not
s = input()
t = s[::-1]
if s == t:
    print("palindrome")
else:
    print("not")

#find the string is anagram or not
s1 = input()
s2 = input()
if len(s1) == len(s2):
    if sorted(s1) == sorted(s2):
        print("it is anagram")
else:
    print("not")

#remove the duplicate characters from the string
s = "aaabbbccsabgd"
s1 = ''
for i in s:
    if s.count(i) <= 1:
        s1 = s1 + i
print(s1)

#
s = "aaabbbccsabgd"
s1 = ''
for i in s:
    if i not in s1:
        s1 = s1 + i
print(s1) 