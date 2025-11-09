#program to find reverse of a given number without str
n=485739549
n1=n
r=0

while n>0:
    l=n%10
    r=(r*10)+l
    n=n//10

print (f"reverse of given number {n1} is {r}")