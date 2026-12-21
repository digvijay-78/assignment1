from model.student import Student
from database.connection import Database
class Dao:
    def __init__(self):
        db=Database()
        self.connection=db.connect()
        self.cursor=self.connection.cursor()
        q ="create table if not exists student18nov (rollno int primary key ,name varchar(20), age int , marks decimal(10,2))"
        self.cursor.execute(q)
    def insert_student(self,student):
        q="insert into student18nov values (%s,%s,%s,%s)"
        v=(student.rollno,student.name,student.age,student.marks)
        self.cursor.execute(q,v)
        self.connection.commit()
        self.cursor.close()
        self.connection.close()
        print("student saved successfully")
    def display(self):
        q="select * from student18nov"
        self.cursor.execute(q)
        student=self.cursor.fetchall()
        st=[]
        for i in student:
            stu=Student(i[0],i[1],i[2],i[3])
            st.append(stu)
        self.cursor.close()
        self.connection.close()
        return st
    def display_name(self,name):
        q="select * from student18nov where name like %s"
        self.cursor.execute(q,("%"+name+"%"))
        student=self.cursor.fetchall()
        st=[]
        for i in student:
            stu=Student(i[0],i[1],i[2],i[3])
            st.append(stu)
        self.cursor.close()
        self.connection.close()
        return st
    def delete(self,name):
        q="delete from student18nov where name =%s"
        self.cursor.execute(q,(name,))
        self.connection.commit()
        aff=self.cursor.rowcount
        self.cursor.close()
        self.connection.close()
        return aff
    def update_student(self,student):
        q="update student18nov set name=%s,age=%s,marks=%s where rollno =%s"
        v=(student.name,student.age,student.marks,student.rollno)
        self.cursor.execute(q,v)
        self.connection.commit()
        aff=self.cursor.rowcount
        self.cursor.close()
        self.connection.close()
        return aff

