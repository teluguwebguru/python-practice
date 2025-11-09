#program to print a number in words with str
n="3201"
words={"0":"Zero","1":"One","2":"Two","3":"Three","4":"Four","5":"Five"}

for i in n:
    print(words[i],end=" ")



