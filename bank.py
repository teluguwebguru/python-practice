balance=1000

def deposit(amount):
    global balance
    balance=balance+amount
    print ("Amount Deposited Successfully!")

def showbal():
    return balance

def sendpayment(amount):
    global balance
    balance=balance-amount
    print("Amount Transferred Successfully!")

