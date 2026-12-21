from database.connection import Database
from model.emp import Emp
class Empdao:
    def saveemp(self,emp):
        print("DAO :saving emp data")

        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q="insert into dbemp1 values(%s,%s,%s)"
        v=(emp.id,emp.name,emp.salary)
        cursor.execute(q,v)
        connection.commit()
        cursor.close()
        connection.close()
        print("emp saved successfully")
    def getallemp(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q="select id,name,salary from dbemp1"
        cursor.execute(q)
        rows=cursor.fetchall()
        emps=[]
        for i in rows:
            emp=Emp(i[0],i[1],i[2])
            emps.append(emp)
        cursor.close()
        connection.close()
        return emps

    
    def getempbyid(self,id):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q="select * from dbemp1 where id=%s"
        cursor.execute(q,(id,))
        row=cursor.fetchone()
        cursor.close()
        connection.close()
        if row is not None:
            emp=Emp(row[0],row[1],row[2])
            return emp
        return None
    def update_emp(self,emp):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q="update dbemp1 set name=%s ,salary=%s where id=%s"
        v=(emp.name,emp.salary,emp.id)
        cursor.execute(q,v)
        connection.commit()
        aff=cursor.rowcount
        cursor.close()
        connection.close()
        return aff
    def delete_emp(self,id):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q="delete from dbemp1 where id=%s"
        cursor.execute(q,(id,))
        connection.commit ()
        affr=cursor.rowcount
        cursor.close()
        connection.close()
        return affr