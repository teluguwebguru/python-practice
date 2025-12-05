#program to demonstrate opening a file by using open() function
f=open("abc.txt","r")
print("f.mode:",f.mode)
print("f.name:",f.name)
print("f.readable():",f.readable())
print("f.writable():",f.writable())
print("f.closed:",f.closed)

f.close()
print("f.closed after f.close():",f.closed)
