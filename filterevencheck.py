#filter function that filters even numbers
l=(2,3,14,17,67,78,23,12,11,65)

r=tuple(filter(lambda n:n%2==0,l))

print (r)