from database.connection import Database
class Dao:
    def addempdao(self,data):
        dao=Database()
        connection=dao.connect()
        cursor=connection.cursor()
        try:
            q="insert into employee values (%s,%s,%s,%s,%s)"
            d=cursor.execute(q,(data.id,data.name,data.dept,data.salary,data.exp))
            connection.commit()
            return d
        except Exception as e:
            print("error:",e)
            return None
        finally:
            cursor.close()
            connection.close()

    def updatedao(self,data):
        dao=Database()
        connection=dao.connect()
        cursor=connection.cursor()
        try:
            q="update employee set emp_name=%s ,salary=%s where emp_id=%s"
            d=cursor.execute(q,(data.name,data.salary,data.id))
            connection.commit()
            return d
        except Exception as e:
            print("error:",e)
            return None
        finally:
            cursor.close()
            connection.close()  
    def displaydao(self):
        dao=Database()
        connection=dao.connect()
        cursor=connection.cursor()
        try:
            q="select * from employee order by salary "
            cursor.execute(q)
            return cursor.fetchall()
             
        except Exception as e:
            print("error:",e)
        finally:
            cursor.close()
            connection.close() 
    def reportdao(self,data):
        dao=Database()
        connection=dao.connect()
        cursor=connection.cursor()
        try:
            q="select * from employee where department=%s"
            cursor.execute(q,(data.dept,))
            d=cursor.fetchall()
            e=[]
            for i in d:
                v=(i)
                e.append(v)
            return e
        except Exception as e:
            print('error',e)
            return
        finally:
            cursor.close()
            connection.close()
    def salarydao(self,dept,per):
        dao=Database()
        connection=dao.connect()
        cursor=connection.cursor()
        try:
            q="update employee set salary =salary+(salary*%s/100) where department=%s"
            cursor.execute(q,(per,dept))
            connection.commit()
            d=cursor.fetchall()
            e=[]
            for i in d:
                e.append(i)
            return e
        except Exception as e:
            print("error",e)
        finally:
            cursor.close()
            connection.close()      
    def displayhighdao(self):
        dao=Database()
        connection=dao.connect()
        cursor=connection.cursor()
        try:
            q="select * from employee where salary=(select max(salary) from employee) " 
            cursor.execute(q)
            return cursor.fetchall() 
        except Exception as e:
            print("error",e)
        finally:
            cursor.close()
            connection.close()   
    def displaydaoavg(self):
        dao=Database()
        connection=dao.connect()
        cursor=connection.cursor()
        try:
            q="select * from employee where salary>(select avg(salary) from employee)"
            cursor.execute(q)
            return cursor.fetchall()
        except Exception as e:
            print("error",e)
        finally:
            cursor.close()
            connection.close() 