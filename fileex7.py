with open("abc6.txt","w") as f:
    f.write("hello")
    l=["python\n","java\n","javascript\n","go\n"]
    f.writelines(l)