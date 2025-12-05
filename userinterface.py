class NegativeAmountError(Exception):
    pass

class ExcessThanBalanceError(Exception):
    pass

import bank as b
print ("************Welcome to TWG Banking Software***********")
while True:
    print("1.Deposit Amount\n2.Show Balance\n3.Send Payment\n4.Exit")
    c=int(input("Please enter your choice[1-4]|:"))
    match(c):
        case 1:
            amount=float(input("Enter amount to be deposited:"))
            try:
                if(amount<0):
                    raise NegativeAmountError("Wrong Literal in amount value")
            except NegativeAmountError:
                print ("Please enter amount greater than 0 rupees.")
            b.deposit(amount)
        case 2:
            bal=b.showbal()
            print(f"Balance in your account is:{bal}")
        case 3:
            amount=float(input("Enter amount to be sent:"))
            if (amount < 0):
                raise NegativeAmountError("Wrong Literal in amount value")
            if (amount>b.balance):
                raise ExcessThanBalanceError("Amount Literal is greater than Balance Literal")
            b.sendpayment(amount)
        case 4:
            print("************Thanks for using our TWG Banking Software. Welcome Again!***********")
            break
        case _:
            print("Please enter correct input between 1 to 4 only")