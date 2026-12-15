#string methods
a = "I am learning python"
print(a.upper())
print(a.lower())
print(a.swapcase())
print(a.title())
print(a.capitalize()) 

#string functions
a = "iamlearningpython"
print(len(a))
print(max(a))
print(min(a)) 

#sorting string
a = "zyxawvuts"
b = sorted(a)
d = "".join(b)
print(d)
c = ""
for i in b:
    c += i
print(c)

#string stripping
a = "   i  am learning pyhton"
print(a)
a.strip()        #to remove extra spaces on both side
a.lstrip()       #to remove extra spaces on left side
a.rstrip()       #to remove extra spaces on right side

#string splitting
a,b = input().split()               #separating strings 
print(a,b)                          

a,b = map(int,input().split())      #separating integers
print(a,b)

#count of characters in a given string
a = "gnanasai"
print(len(a))
print(a.count("n"))
print(a.count("a"))

#replace method
a = "abcDefgD"
print(a)
a.replace("D","d")

#find method  -  position of a string
a = "abc DefgD"
a.find("e")

#startswith && endswith
a = "abc DefgD"
print(a.startswith("ba"))
print(a.endswith("gD"))

#islower && isupper
a = "adfvgbv"
print(a.islower())
b = "RFVREGETGz"
print(b.isupper())

#join
w = ["a","b"]
s = " ".join(w)
print(s)

#questions
#q1
a = input()
print(a.isalpha())

#q2
b = input()
print(b.isnumeric())

#q3
c = input()
print(c.isalnum())

#q4
d = input()


#q5
p = "   Python Programming     "
print(p.strip())

#q6
d = "   Data Analytics"
print(d.lstrip())



