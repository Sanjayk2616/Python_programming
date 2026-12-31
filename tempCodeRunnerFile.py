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