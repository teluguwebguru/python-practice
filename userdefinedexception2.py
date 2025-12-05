#driving license age eligibility check

#1.create error class
class InEligibleError(Exception):
    pass

#when to raise, what tech error msg to show
def checkage(age):
    if age>=18:
        print (f"You are allowed to apply for new driving license with age {age}")
    else:
        raise InEligibleError("Wrong Literal")

print ("checking for first person with age 20")
checkage(20)

print ("checking for second person with age 17")
try:
    checkage(17)
except InEligibleError:
    print ("Your age is not eligible to apply for driving license. Required Minimum age is 18.")

print ("checking for third person with age 27")
checkage(27)
