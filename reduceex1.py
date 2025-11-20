from functools import reduce

l=[1,2,3,4,5,6,7]

print(int(reduce(lambda x,y:x+y,l)))