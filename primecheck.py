#program to check whether given number is prime or not
#1 : read n
n=int(input("enter n value:"))


for i in range(2,n):
    if n%i==0:
        print ("Not Prime")
        break
else:
    print ("prime")


