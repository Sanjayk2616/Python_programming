"""

dictionaries - it is used to store data in key value pair
it can be represented with {} or dict()

properties:-
ordered
mutable
indexed by keys
iterable
unique keys
duplicate values accepted
heterogenous
dynamic size
nested structures supported
keys are hashable

"""
# dictionary
d = dict()
d1 = {}
print(d)
print(type(d))

# creating dictionary dynamically
d = eval(input())
print(d)

s = {"id":101 , 'name':"Ravi" , 'course':"python"}
print(s)
print(s['id'])
print(s['name']) 
print(s['course'])
for i in s:
    print(i)
for i in s.values():
    print(i)
for i,j in s.items():
    print(f'{i}:{j}')


s = {"id":101 , 'name':"Ravi" , 'course':"python"}
s['id'] = 102               #dict updation
print(s)
s['city'] = 'vizag'         #dict adding element
print(s) 
del s['name']
print(s)

# accessing using methods
s = {'id': 102, 'name': 'Ravi', 'course': 'python', 'city': 'vizag'}
print(s.get('name'))
print(s.keys())
print(s.values())
print(s.items())
# remove methods
s.pop('id')
print(s)
s.popitem()
print(s) 
s.clear()
print(s)

# nested dictionary
students = {
    's1' : {'name':'sanjay','age':22} ,
    's2' : {'name':'sampath','age':21}
} 
print(students)
print(students['s1']['age'])
# functions
print(len(students))
print(max(students))
print(min(students))
z = students.copy()
print(z) 

# questions
# create a dictionary containing 5 students names as keys and their marks as values display the total number of entries
d = {'sanjay':85,'sampath':65,'bhuvan':50,'havish':100,'raju':48}
print(d)
print(len(d)) 

#q2
p = {'car':800000 , 'bike':100000 , 'truck':2000000 , 'van':500000 , 'ship':40000000}
print(p.keys())

#q3
e = {'e1':80000 , 'e2':10000 , 'e3':20000 , 'e4':50000 , 'e5':40000}
print(e.values())

#q4
c = {'india':'delhi' , 'japan':'tokyo' , "china":'beijing' , "usa":"washington dc" , 'france':'paris'}
print(c.items()) 

#q5
m = {'oneplus':25000 , 'realme':40000 , 'redmi':30000 , 'samsung':45000 , 'apple':75000}
print(m)
m.pop('oneplus')
print(m)

#q6
d = {'c1':1234567890 , 'c2':1357924680 , 'c3':1237894560 , 'c4':1256893470 , 'c5':9087654321 }
d['c1'] = 6789012345
print(d)

