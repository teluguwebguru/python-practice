#reverse module that returns reverse of a given number through findrev function
def findrev(n):
    rev=0
    while n > 0:
        l = n % 10
        rev = (rev * 10) + l
        n = n // 10
    return rev