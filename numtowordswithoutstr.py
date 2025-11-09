#program to convert num to words without str
#1.finding reverse of given number
n=3546
n1=n
r=0

while n>0:
    l=n%10
    r=(r*10)+l
    n=n//10

#r -> reverse of number -> 6453
print (f"given number is {n1}")
print (f"rev of given number is {r}")
words={0:"Zero",1:"One",2:"Two",3:"Three",4:"Four",5:"Five",6:"Six"}
while(r>0):
    l=r%10
    print (words[l],end=" ")
    r=r//10
