i = 0
while i < 10:
    i += 1
    if i == 3:
        continue
    print(i)

#print 1 to 20 num = 12 stop loop
i = 0
while i <= 20:
    i += 1
    if i == 13:
        break
    print(i)

#
sum = 0
while True:
    num = int(input())
    if num != 0:
        sum += num
    else:
        break
print(sum)

#
pin = '123sk'
i = 1
while i <= 3:
    pass_w = input()
    if pin == pass_w:
        print("Accepted")
        break
    else:
        print("try again")
    i += 1
else:
    print("try later")

#print 1 to 50 numbers and not print values after numbers divisible by both 5 and 7
i = 1
while i <= 50:
    if i%5 == 0 and i%7 == 0:
        break
    else:
        print(i)
        i += 1                

#
while True:
    marks = int(input())
    if marks == -1:
        break
    else:
        print(marks)
        
