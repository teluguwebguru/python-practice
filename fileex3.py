#reading input from the user and write it into a file
with open("abc5.txt","a") as f:
    while True:
        s = input("enter some text to write into file")
        if s!="$":
            f.write(s)
        else:
            break