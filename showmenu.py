def show():
    print("*******************Welcome to TWG Menu Software***************")
    interested=[]
    while True:
        print("1.New Enrollment\n2.Delete Enrollment\n3.Show Enrollments\n4.Exit")
        try:
            c = int(input("please enter your choice[1-4]:"))
        except ValueError:
            print ("Please enter input from 1 to 4 only")
            c=int(input("please enter your choice[1-4]:"))

        match c:
            case 1:
                print("New Enrollment Selected")
                rno=int(input("enter rno of the student:"))
                interested.append(rno)
                print(f"student with rno : {rno} is successfully enrolled.")
            case 2:
                print("Delete Enrollment Selected")
                rno = int(input("enter rno of the student:"))
                interested.remove(rno)
                print(f"student with rno : {rno} is successfully un enrolled.")

            case 3:
                print ("List of Enrolled Students:",interested)
            case 4:
                print("******************Thanks for using our software.Welcome again***************")
                break
            case _:
                print("Wrong input. please enter input between 1 to 3 only.")



