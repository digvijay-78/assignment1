from service.empservice import Service
from model.emp import Emp


service=Service()
while True:
    print('''========== EMPLOYEE PAYROLL MANAGEMENT SYSTEM ==========

1. Add Employee
2. Update Employee
3. Display All Employees
4. Department-wise Employee Report
5. Salary Increment
6. Display Highest Paid Employee
7. Display Employees Above Average Salary
8. Exit

========================================================''')
    a=input("Enter your choice:")
    if a=="1":
        print("Add Employee")
        id=int(input("enter the id:"))
        name=input("enter the name:")
        dept=input("enter the dept:")
        salary=float(input("enter the salary:"))
        exp=int(input("enter the exp :"))
        model=Emp(id,name,dept,salary,exp)
        service.addservice(model)
    elif a=="2":
        print("Update Employee")
        id=int(input("enter the id:"))
        name=input("enter the name:")
        salary=float(input("enter the salary:"))
        model=Emp(id,name,None,salary,None)
        service.updateservice(model)
    elif a=="3":
        print("Display All Employees")
        service.displayservice()
    elif a=="4":
        print("Department-wise Employee Report")
        dept=input("enter the dept:")
        model=Emp(None,None,dept,None,None)
        service.reportservice(model)
    elif a=="5":
        print('Salary Increment')
        dept=input("enter the dept:")
        per=int(input("Enter Increment Percentage:"))
        service.salaryservice(dept,per)
    elif a=="6":
        print("Display Highest Paid Employee")
        service.displayhighservice()
    elif a=="7":
        print("Display Employees Above Average Salary")
        service.displayavgservice()
    elif a=="8":
        print("thankyou")
        break
    else:
        print("invalid choice")