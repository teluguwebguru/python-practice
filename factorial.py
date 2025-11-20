#factorial program using for loop
def fact(n):
    p=1
    for i in range(n,0,-1):
        p=p*i
    print (p)

fact(10)