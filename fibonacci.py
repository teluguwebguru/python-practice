#program to print 100 below fibonacci series
a=0
b=1
c=a+b #c=1

while c<=100:
    print(c,end=" ") #13
    a=b
    b=c
    c=a+b #21