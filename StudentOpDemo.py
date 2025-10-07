#Main Program
from StudentExcept import *
from StudentMenu import menu
from StudentOp import add_student, del_student, view_single_student, view_all_student, update_student
while(True):
    menu()
    try:
        ch=int(input("Enter Your Choice:"))
        match(ch):
            case 1:
                try:
                    add_student()
                except InvalidMarkError:
                    print("Enter MArks Inbetween 0 - 600.")
                except ValueError:
                    print("Invalid Error")
            case 2:
                try:
                    del_student()
                except ValueError:
                    print("Invalid Error")
                except InvalidStudentError:
                    print("Student Details Not Available")
            case 3:
                try:
                    update_student()
                except InvalidStudentError:
                    print("Student Details Not Available")
                except ValueError:
                    print("Enter Valid Student ID.")
            case 4:
                try:
                    view_single_student()
                except ValueError:
                    print("Invalid Student...")
            case 5:
                view_all_student()

            case 6:
                print("Thank You For Using This.")
                break
            case _:
                print("You Enter Wrong Number, Please Select 1-6!!!...")
    except ValueError:
        print("Invalid, Please Select Above Numbers.")