#program to demonstrate decorators concept
#step-2:define a decorator function that accepts an argument.it contains an inner function.
#decorator function must return name of the inner function
#step-3:inner function uses normal function
def decor(f):
    def sayhellowelcome():
        s=f()
        print (s,"Welcome")
    return sayhellowelcome

#step-1: define a normal function
#step-4:write a decorator above normal function
@decor
def sayhello():
    return "hello"

#step-5:call normal function
sayhello()
