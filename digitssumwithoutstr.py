#program to find sum of all digits of a number without str
n=3456
n1=n  #n value preserve - n1
s=0

#extract each digit from right end and sum with s.

while n>0: #this loop will run until condition becomes false
    l=n%10  #last digit retrieved and saved into l
    s=s+l  #temporary sum result of s and l stored into s
    n=n//10  #new n value derived by removing last bit from previous n

print (f"sum of digits of number {n1} is {s}")