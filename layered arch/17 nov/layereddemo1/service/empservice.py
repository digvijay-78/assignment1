from dao.empdao import Empdao
class Empservice:
    def addemp(self,emp):
        if emp.id<0:
            print("id must be positive")
            return 
        if emp.name.strip()=="":
            print("name cant be null")
            return 
        print("service: add emp request")
        dao=Empdao()
        dao.saveemp(emp)
    def displayallemp(self):
        dao=Empdao() 
        emps=dao.getallemp()
        if len(emps)==0:
            print("no emp found")
            return
        for emp in emps:
            print("ID :" ,emp.id)
            print("name:",emp.name)
            print("salary",emp.salary)
    def search_emp(self,eid):
        dao=Empdao() 
        emp=dao.getempbyid(eid)
        if emp is None:
            print("emp not found")
        else:
            print("id :",emp.id)
            print("name :",emp.name)
            print("salary",emp.salary)
                        