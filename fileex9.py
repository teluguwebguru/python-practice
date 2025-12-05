#program to demonstrate csv reader
import csv
with open("xyz.csv","r") as f:
    r=csv.reader(f)
    print(r,type(r))

    for i in r:
        for j in i:
            print (j)