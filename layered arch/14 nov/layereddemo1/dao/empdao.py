from database.connection import Database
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
