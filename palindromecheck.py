#program to check whether given number is palindrome or not
n=12121
n1=n
r=0

while n>0:
    l=n%10
    r=(r*10)+l
    n=n//10

if r==n1:
    print(f"given number is palindrome")
else:
    print(f"given number is not palindrome")
