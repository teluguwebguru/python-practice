#program to copy contents of abc.txt file into def.txt file
#step 1:open abc.txt in read mode, and def.txt in write mode.
#step 2: read content from abc.txt and write into def.txt
with open("abc.txt","rt") as fr:
    with open("def.txt","wt") as fw:
        s=fr.read()
        fw.write(s)
