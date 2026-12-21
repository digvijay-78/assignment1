from service.servies import Services
from model.student import Student
print("welcome")
s=Services()
while True:
    print('''Menu
    1. insert student
    2.  display all
    3. get by name 
    4. delete student
    5.update student
    ''')
    n=input("enter choice :")
    match n:
        case "1":
            roll=int(input("enter the rollno"))
            name=input("enter the name")
            age=int(input("enter the age"))
            marks=int(input("enter the marks"))
            student=Student(roll,name,age,marks)
            s.insert(student)
        case "2":
            s.get_student()
        case "3":
            name=input("enter the name")
            s.getbyname(name)
        case "4":
            name=input("enter the name")
            s.remove(name)
        case "5":
            rollno=int(input("enter the roll no"))
            name=input("enter the name")
            age=int(input("enter the age"))
            marks=int(input("enter the marks"))
            student=Student(rollno,name,age,marks)
            s.update(student)
        case "6":
            print("thankyou for visting")
            break
        case _:
            print("invalid choice")