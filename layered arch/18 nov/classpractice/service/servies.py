from dao.studentdao import Dao
dao=Dao()
class Services:
    def insert(self,student):
        if student.rollno<0:
            print("roll no must be positive")
            return
        if student.name.strip()=="":
            print("name cant be empty")
            return
        if student.age <0 and student.age>=100:
            print("age must be between 0 to 100")
            return
        if student.marks <=0 and student.marks>=100:
            print("marks must be between 0 to 100")
            return
        print("student added successfully")

        dao.insert_student(student)
    def get_student(self):
        s=dao.display()
        if len(s)==0:
            print("student not found")
            return 
        for i in s:
            print("roll no :",i.rollno)
            print("name :",i.name)
            print("age :",i.age)
            print("marks :",i.marks)
    def getbyname(self,name):
        s=dao.display_name(name)
        if len(s)==0:
            print("student not found")
            return 
        for i in s:
            print("roll no :",i.rollno)
            print("name :",i.name)
            print("age :",i.age)
            print("marks :",i.marks)       
    def remove(self,name):
        aff=dao.delete(name)
        if aff>0:
            print("student deleted successfully")
        else:
            print("student not found")
    def update(self,student):
        aff=dao.update_student(student)
        if aff>0:
            print("student deleted successfully")
        else:
            print("student not found")
