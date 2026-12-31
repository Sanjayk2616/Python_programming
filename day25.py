#duplicate elements from list
l = list(map(int,input().split()))
s = set(l)
print(s)

#check whether the strings are angrams or not
a = input()
b = input()
l = list(a)
l.sort()
k = list(b)
k.sort()
if len(a) == len(b):
    if l == b:
        print("It is a Anagram")
else:
    print("It is a not an Anagram")

#frequency
num = int(input("Enter your number: "))
l = [1,2,3,4,1,2,3,4,1,2,1,2,33,47,8,8,7,7,8,5,5]
def frequency(a):
    count = 0
    for i in l:
        if i == a:
            count += 1
    print(f"Frequency of {a} is {count}")
frequency(num)

#even and odd
l = list(map(int,input().split()))
l1 = []
l2 = []
def numtype():
    for i in l:
        if i%2 == 0:
            l1.append(i)
        else:
            l2.append(i)
    print("Even list:",l1,"Odd list:",l2)
numtype()

#take a list find the sum,average,min,max of all the elements in the list
l = list(map(int,input().split()))
l.sort()
k = len(l)
def op():
    sum = 0
    for i in l:
        sum += i
    print("sum is",sum)
    print("Avg is",sum/k)
    print("maximum is ",l[-1])
    print("minimum is ",l[0])
op()

