def showmenu():
    marks={}
    print ("**************Welcome to TWG Campus Management Software***********")
    while True:
        print ("1.Marks Entry\n2.Marks Display\n3.Student-wise Marks\n4.Delete Entry\n5.Exit")
        try:
            c=int(input("Please enter your choice[1-5]:"))
        except ValueError:
            print ("please enter 1 to 5 only.")
            c = int(input("Please enter your choice[1-5]:"))

        match(c):
            case 1:
                r=input("enter rno")
                try:
                    m=int(input("enter marks"))
                except ValueError:
                    print("please enter integer value only.")
                    m = int(input("Please enter marks:"))
                if m>=0:
                    marks.update({r:m})
                    print ("marks stored successfully")
                else:
                    print("Negative marks not allowed.")

            case 2:
                print("Total students marks:")
                for r,m in marks.items():
                    print (f"marks of student with rno {r} is:{m}")

            case 3:
                rno = input("enter rno")
                try:
                    print(f"marks of student with rno {rno} is {marks[rno]}")
                except KeyError:
                    print(f"No student available with rno {rno}")

            case 4:
                rno = input("enter rno")
                try:
                    marks.pop(rno)
                    print("student marks deleted successfully")
                except KeyError:
                    print(f"No student available with rno {rno}")

            case 5:
                print ("==========Thanks for using our software. Welcome Again!===========")
                break
            case _:
                print("Wrong input. please enter 1 to 5 only.")

showmenu()

