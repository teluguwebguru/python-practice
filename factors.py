#program to find factors of a given number
#1.read n
n=int(input("enter n:"))

#2.find factors
for i in range(1,n+1):
    if n%i==0:
        print (i,end=" ")