t = (5,6,7,8,9)
l = list(t)
print(l)
print(type(l))
s = set(t)
print(s)
print(type(s))

#questions
#q1
p_price = "1499.50"
price = float(p_price)
price += 200
print(price)

#q2
age = "25"
a = int(age)
a += 5
print(a)

#q3
bal = "25000"
balance = float(bal)
balance += 5000
print(balance)

#q4
m1 , m2 , m3 = "85" , "90" , "78"
m = int(m1)
n = int(m2)
o = int(m3)
print(m + n + o)

#q5
salary = "35000.75"
s = float(salary)
print(s * 12)

#q6
dis = "12.5"
d = float(dis)
print(d * 1000)

#q7
height = "5.8"
h = float(height)
print(h)

#q8
b = "1250"
bill = float(b)
bill += (0.05 * (bill))
print(bill)

#q9
p1 = "5"
p2 = "8"
p , y = int(p1) , int(p2)
print(p + y)

#q10
i1 = "101"
i2 = "102"
i3 = "103"
i,j,k = int(i1),int(i2),int(i3)
print(i+j+k)

#q11
l = ["4500","6000","7500"]
ln = list(map(int,l))
print(ln)

#q12
l = ["85.5","90.0","76.5"]
l1 = list(map(float,l))
print(l1)

#q13
li = ["22 25 30"]
i = list(map(int,li.split()))
print(i)

#q14
r = "4.5"
r1 = float(r)
print(r1)

#q15
t = "98.6"
f = float(t)
print(f)
