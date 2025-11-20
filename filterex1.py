#filter example - 1
l=[10,20,30,40,50,60,70,80,90,100]

r=list(filter(lambda n:n%20==0,l))

print(f"result is:{r}")
