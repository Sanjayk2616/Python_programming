"""
Types of arguments
1)Positional Arguments:
  Arguments are assigned according to their position
  The order of arguments must be maintained
                         
2)Default Arguments
3)KeyWord Arguments
4)Variable Length Positional Arguments
5)Variable Length Keyword Arguments
"""
# default arguments 
def details(name,marks,course = 'python'):
    print(f'Name:{name} , Marks:{marks} , Course:{course}')
details("Sanjay",85)
details("Sampath",90)
details("Charan",90)
details("Raju",80)

# keyword arguments 
def vote(name,age):
    if age>=18:
        print("u can vote",name,"and ur age:",age)
    else:
        print("not")
vote(name="sanjay",age=23)
vote(age=22,name="sampath") 

# variable length positional arguments
def add(*a):
    print(sum(a))
add(5,3,8,9,10)

# variable length keyword arguments
def details(name,course,**kwargs):
    print(f"my name is {name} and my course is {course} and My personal details are: {kwargs}")
details("sanjay" ,"python" , place = "Vizag" , marks =90 , rank=5)
