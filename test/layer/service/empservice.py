from dao.empdao import Dao
dao=Dao()
class Service:
    def addservice(self,data):
        if data.salary<0:
            print("salary cannot be negative")
            return
        if data.exp<0:
            print("exp. cannot be negative")
            return
        dao.addempdao(data)
        print("Employee added successfully!")

    def updateservice(self,data):
        if data.salary<0:
            print("salary cannot be negative")
            return
        dao.updatedao(data)
        print("Employee details updated successfully!")

    def displayservice(self):
        print(dao.displaydao())

    def reportservice(self,data):
        print('''Employees in  Department
--------------------------------''')
        print(dao.reportdao(data))
        m=dao.reportdao(data)
        print("total emp:",len(m))
        n=0
        for i in m:
            n+=int(i[3])
        print("avg is ",n)
    def salaryservice(self,dept,per):
        print("Salary increment applied successfully!")
        print("Number of employees updated:",len(dao.salarydao(dept,per)))
    def displayhighservice(self):
        print("Display Highest Paid Employee")
        for i in dao.displayhighdao():
            print("Employee ID:",i[0])
            print("Employee name",i[1])
            print("department",i[2])
            print("salary",i[3])
            print("expt",i[4])
    def displayavgservice(self):
        print("Employees Having Salary Above Average")
        for i in dao.displaydaoavg():
            print("Employee ID:",i[0])
            print("Employee name",i[1])
            print("department",i[2])
            print("salary",i[3])
            print("expt",i[4])