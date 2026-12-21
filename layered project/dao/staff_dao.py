from database.connection import Database
class Staffdao:
    def logins_dao(self,i,pin):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select STAFF_ID,STAFF_NAME,ROLE from STAFF where STAFF_ID=%s and PIN=%s and STATUS='ACTIVE' '''
        try:
            cursor.execute(q,(i,pin))
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("data error:",e)
            return []
        finally:
            cursor.close()
            connection.close()
    def insert_staff_dao(self,data):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''insert into STAFF(STAFF_NAME,PHONE,ROLE,SALARY,STATUS,PIN) values (%s,%s,%s,%s,'ACTIVE',%s)'''
        try:
            cursor.execute(q,(data.name,data.phone,data.role,data.salary,data.pin))
            connection.commit()
            return cursor.rowcount
        except Exception as e:
            connection.rollback()
            print("data error:",e)
            return -1
        finally:
            cursor.close()
            connection.close()
    def get_all_staff_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q="select STAFF_ID,STAFF_NAME,PHONE,ROLE,SALARY,STATUS from STAFF"# * pin bata deta hai
        try:
            cursor.execute(q)
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("data error:",e)
            return []
        finally:
            cursor.close()
            connection.close()
    def find_staff_id_dao(self,i):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q="select STAFF_ID,STAFF_NAME,PHONE,ROLE,SALARY,STATUS from STAFF where STAFF_ID=%s"
        try:
            cursor.execute(q,(i,))
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("data error:",e)
            return []
        finally:
            cursor.close()
            connection.close()

    def find_staff_phone_dao(self,p):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select STAFF_ID,STAFF_NAME,PHONE,ROLE,SALARY,STATUS from STAFF where PHONE=%s'''
        try:
            cursor.execute(q,(p,))
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("data error:",e)
            return []
        finally:
            cursor.close()
            connection.close()
    def search_staff_dao(self,t):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        like="%"+t+"%"
        q='''select STAFF_ID,STAFF_NAME,PHONE,ROLE,SALARY,STATUS from STAFF where STAFF_NAME like %s or PHONE like %s or ROLE like %s'''
        try:
            cursor.execute(q,(like,like,like))
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("data error:",e)
            return []
        finally:
            cursor.close()
            connection.close()
    def update_staff_dao(self,i,n,p,r,s):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''update STAFF set STAFF_NAME=%s,PHONE=%s,ROLE=%s,SALARY=%s where STAFF_ID=%s'''
        try:
            cursor.execute(q,(n,p,r,s,i))
            connection.commit()
            return cursor.rowcount
        except Exception as e:
            connection.rollback()
            print("data error:",e)
            return -1
        finally:
            cursor.close()
            connection.close()
    def status_staff_dao(self,i,s):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''update STAFF set STATUS=%s where STAFF_ID=%s'''
        try:
            cursor.execute(q,(s,i))
            connection.commit()
            return cursor.rowcount
        except Exception as e:
            connection.rollback()
            print("data error:",e)
            return -1
        finally:
            cursor.close()
            connection.close()
    def pin_staff_dao(self,i,pin):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''update STAFF set PIN=%s where STAFF_ID=%s'''
        try:
            cursor.execute(q,(pin,i))
            connection.commit()
            return cursor.rowcount
        except Exception as e:
            connection.rollback()
            print("data error:",e)
            return -1
        finally:
            cursor.close()
            connection.close()
    def staff_attend_dao(self,i,d,s):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''insert into ATTENDANCE(STAFF_ID,ATT_DATE,STATUS) values (%s,%s,%s) on duplicate key update STATUS=%s'''
        try:
            cursor.execute(q,(i,d,s,s))
            connection.commit()
            return cursor.rowcount
        except Exception as e:
            connection.rollback()
            print("data error:",e)
            return -1
        finally:
            cursor.close()
            connection.close()
    def attend_staff_list_dao(self,d):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select s.STAFF_ID,s.STAFF_NAME,s.ROLE,ifnull(a.STATUS,'NOT MARKED') from STAFF s left join ATTENDANCE a on s.STAFF_ID=a.STAFF_ID and a.ATT_DATE=%s where s.STATUS='ACTIVE' order by s.STAFF_ID'''
        try:
            cursor.execute(q,(d,))
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("data error:",e)
            return []
        finally:
            cursor.close()
            connection.close()
    def bill_staff_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select s.STAFF_ID,s.STAFF_NAME,s.ROLE,count(sa.SALE_ID),ifnull(sum(sa.GRAND_TOTAL),0) from STAFF s left join SALES sa on s.STAFF_ID=sa.STAFF_ID group by s.STAFF_ID,s.STAFF_NAME,s.ROLE order by s.STAFF_ID'''
        try:
            cursor.execute(q)
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("data error:",e)
            return []
        finally:
            cursor.close()
            connection.close()