#decorator example that extends the normal functionality of a function
def mydecor(x):
    def myinner():
        userinput=x()
        print(userinput.upper())
    return myinner

@mydecor
def getinput():
    s=input("enter any sentence:")
    return s

getinput()