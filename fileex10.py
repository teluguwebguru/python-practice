#program to demonstrate csv writer
import csv
with open("xyz1.csv","w") as f:
    h=["empid","ename","desg"]
    d=[[1,"abc","ceo"],[2,"def","manager"],[3,"xyz","developer"]]
    w=csv.writer(f)
    w.writerow(h)
    w.writerows(d)