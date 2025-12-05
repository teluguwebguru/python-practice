#program to demonstrate opening a file by using with open() as function
with open("abc.txt","r") as f:
    print("f.mode:", f.mode)
    print("f.name:", f.name)
    print("f.readable():", f.readable())
    print("f.writable():", f.writable())
    print("f.closed:", f.closed)
print("f.closed after indentation block:", f.closed)
print("hi")


