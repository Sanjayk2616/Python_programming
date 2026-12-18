"""
tuple - it is a sequence datatype and it is enclosed with parentheisis() 
characteristics:-
it is ordered
it is immutable
it allows duplicates
it is iterable
it is hetrogenous
these are faster than lists
"""
t = (10,)
print(t)
print(type(t))

t = (10,20,"hi",89,90)
print(t)
t = (10,10,10,20)
print(t)


#acessing
t = (10,20,30,40,50,60,70,78)
print(t)
print(t[0:4])
print(t[-1])
print(t[:-3])
print(t[-3:])


t = tuple(map(int,input().split()))
print(t)

#converting tuple to list and vice versa
t = (1,2,3)
print(t)
l = list(t)
print(l)
l.append(4)
t = tuple(l)
print(t)

t = (1,2,3,4,5,6)
for i in t:
    print(i)

#questions
#q1
fruits = ('mango','apple','orange','pineapple','guava')
print(fruits[0],fruits[-1])

#q2
t = (1,2,3,4,5,6,7,8,9)
print(t[2],t[4],t[6])

#q3
t = ('vizag','srikakulam','pendhurti','nad','gajuwaka','tuni','pune','delhi','tuni','pune')
print(t[:5])

#q4
t = (1,2,3,4,5,6,7,8)
print(t[-4:])

#q5
t = ('html','java','python','react','css','nodejs','api')
print(t[2:6])

#q6
t = ("mobile",'laptop','camera','pc','watch')
l = list(t)
l.extend(['cpu','speaker'])
print(l)

#q7
n = (1,2,3,4,5,6)
l = list(n)
l[2] = 9
t = tuple(l)
print(t)

#q8
employee = ('sanjay',"sampath","havish",'bhuvan','rohith')
for i in employee:
    print(i)

#q9
t = (1,2,3,4,5,6,7,8,9,0)
for i in t:
    if i%2 == 0:
        print(i)

#q10
t = ('html','java','python','react','css')
l = len(t)
for i in range(0,l):
    print(i,t[i])  
