#program to find sum of first and last digits of a number without str
n=3456
l=0
f=0

#find last digit
l=n%10
print (f"last digit is {l}")   # l=6

#find first digit
while n>0:
    f=n%10
    print (f"first digit is {f}")
    n=n//10
    print (f"n value is {n}")

print (f"sum of {f} and {l} is {f+l}")