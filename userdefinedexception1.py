class MyError(Exception):
    pass

print ("******welcome***********")
marks=int(input("enter marks"))
try:
    if marks<40:
        raise MyError("tech error msg: hello you are failed")
except MyError:
    print ("Hello .. please check your entered marks. 40 below means failed.")
print ("good bye")