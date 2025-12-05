#copy contents of one image file into another image file
#step 1:open logo.png in read mode, and logo1.png in write mode.
#step 2: read content from logo.png and write into logo1.png
with open("logo.png","rb") as fr:
    with open("logo1.png","wb") as fw:
        fw.write(fr.read())