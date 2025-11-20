#recursion - loops alternative
#recursion: a function calling itself
def f1(s,e):
    if s<=e:
        print ("i am function 1")
    else:
        return
    s=s+1 #2
    f1(s,e)

#main code
f1(1,10)

