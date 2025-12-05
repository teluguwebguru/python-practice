#two numbers division
print ("welcome")
try:
    a = int(input("enter a value:"))
    b=int(input("enter b value:"))
    c = a / b
    print(c)
except ValueError:
    print ("please enter integer inputs only")
except ZeroDivisionError:
    print ("b value must not be zero")
except:
    print ("Please check your input correctly")
else:
    print("there are no errors/exceptions in try block")
finally:
    print("i am in finally")



print ("good bye")


