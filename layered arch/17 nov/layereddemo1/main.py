from service.empservice import Empservice
from model.emp import Emp
print("welcome")

service=Empservice()

while True:
    print("1. for add emp")
    print("2. display all emp")
    print("3. search by id")
    print("6. exit")
    n= int(input("enter choice"))
    if n==1:
        id=int(input("enter id"))
        name=(input("enter name"))
        salary=float(input("enter salary"))
        emp=Emp(id,name,salary)
        service.addemp(emp)
    elif n==2:
        service.displayallemp()
    elif n==3:
        eid=int(input("enter emp id to search :"))
        service.search_emp(eid)
    elif n==6:
        print("application clossed")
    else:
        print("invalid choice")
