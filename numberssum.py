#program to find sum of first n numbers
#1.read n
n=int(input("enter n value:"))

sum=0

i=1
while i<=n:
    sum=sum+i
    i=i+1

print (f"result is:{sum}")