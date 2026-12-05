'''
    Type Conversion
    It is a process of converting from one datatype to another datatype
    1)Int -> float
    2)float -> int
    3)int&float -> string
    4)string -> int&float(numerical string)
'''
a = "10"
b = int(a)
print(b)
type(b)
c = float(a)
print(c)
d = int(c)
print(d)
print(int(c))

a = 10.39
b = 9.20
print(a+b)
print(int(a+b))

g = "sai"
p = "gnanu"
print(g+p)

a = "10"
b = "20"
print(a*b)
print(int(a+b))
print(int(a)+int(b))