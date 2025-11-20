#program to find whether sum of given two numbers is greater than 100 or not
def sum(a,b):
    s=a+b
    return s

def check(a,b):
    res=sum(a,b) #function call 2
    if res>100:
        print("yes")
    else:
        print("no")

#main code
check(80,50) #function call 1