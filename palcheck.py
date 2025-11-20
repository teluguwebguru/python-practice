import reverse

n=int(input("enter a number"))
r=reverse.findrev(n)

if n==r:
    print(f"{n} is a palindrome")
else:
    print(f"{n} is not a palindrome")
