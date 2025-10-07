#File Name & Module Name
from StudentExcept import *
from Validation import name_validation
students= []
#1
def add_student():
    sno=int(input("Enter Student ID:"))
    for student in students:
        if student[0]==sno: #Check Student Details Exist or Not.
            print("This Student Details Exist.")
            break
    while(True):
        try:
            name=input("Enter Your Name:")
            name_validation(name)
        except (InvalidNameError, SpaceError, ZeroLengthError):
            print(f"{name} is a Invalid Name...Try Again")
        else:
            break
    while(True):
            marks=float(input("Enter Your marks out of 600:"))
            if marks not in range(0,601):
                raise InvalidMarkError
            else:
                break
    students.append([sno, name, marks])
    print("Student Details Saved Successfully !")
#2
def del_student():
    sno=int(input("Enter Student ID For Delete Details:"))
    for student in students:
        if student[0]==sno:
            students.remove(student)
            print("Student Details Deleted Successfully")
            return
        raise InvalidStudentError
#3
def update_student():
    sno=int(input("Enter Student ID For Update:"))
    for student in students:
        if student[0]==sno:
            while (True):
                try:
                    name = input("Enter Your Name:")
                    name_validation(name)
                except (InvalidNameError, SpaceError, ZeroLengthError):
                    print(f"{name} is a Invalid Name...Try Again")
                else:
                    break
            while (True):
                marks = float(input("Enter Your marks out of 600:"))
                if marks not in range(0, 601):
                    raise InvalidMarkError
                else:
                    break
            student[1]=name
            student[2]=marks
            print("Student Details Updated Successfully.")
        else:
            print("Student Details Not Found...")
#4
def view_single_student():
    sno=int(input("Enter Student ID to View Details:"))
    for student in students:
        if student[0]==sno:
            print(f"\t\tStudent ID:{student[0]}\n\t\tStudent Name:{student[1]}"
                  f"\n\t\tStudent Marks:{student[2]}")
        print("Student Not Found")
#5
def view_all_student():
    if len(students)==0:
        print("Student List is Empty.")
    else:
        for student in students:
            print(f"\t\tStudent ID:{student[0]}\n\t\tStudent Name:{student[1]}"
                  f"\n\t\tStudent Marks:{student[2]}")
