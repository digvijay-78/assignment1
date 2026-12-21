from database.connection import Database
class Customerdao:
    def insert_customer_dao(self,data):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''insert into CUSTOMERS(CUSTOMER_NAME,PHONE,ADDRESS) values (%s,%s,%s)'''
        try:
            cursor.execute(q,(data.name,data.phone,data.address))
            connection.commit()
            return cursor.rowcount
        except Exception as e:
            connection.rollback()
            print("data Error:",e)
            return -1
        finally:
            cursor.close()
            connection.close()
    def get_allc_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select CUSTOMER_ID,CUSTOMER_NAME,PHONE,ADDRESS from CUSTOMERS '''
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
    def findc_phone_dao(self,p):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select CUSTOMER_ID,CUSTOMER_NAME,PHONE,ADDRESS from CUSTOMERS where PHONE=%s'''
        try:
            cursor.execute(q,(p,))
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("data Error:",e)
            return []
        finally:
            cursor.close()
            connection.close()
    def searchc_dao(self,t):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        like ="%"+t+"%"
        q='''select CUSTOMER_ID,CUSTOMER_NAME,PHONE,ADDRESS from CUSTOMERS where CUSTOMER_NAME like %s or PHONE like %s'''
        try:
            cursor.execute(q,(like,like))
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("data error:",e)
            return []
        finally:
            cursor.close()
            connection.close()   
    def updatec_dao(self,i,n,p,a):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''update CUSTOMERS set CUSTOMER_NAME=%s,PHONE=%s,ADDRESS=%s where CUSTOMER_ID=%s'''
        try:
            cursor.execute(q,(n,p,a,i))
            connection.commit()
            return cursor.rowcount
        except Exception as e:
            connection.rollback()
            print("data Error:",e)
            return -1
        finally:
            cursor.close()
            connection.close()  
    def chistory_dao(self,i):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select BILL_NUMBER,SALE_DATE,SUBTOTAL,DISCOUNT,TAX_AMOUNT,GRAND_TOTAL,PAYMENT_METHOD from SALES where CUSTOMER_ID=%s order by SALE_ID desc'''
        try:
            cursor.execute(q, (i,))
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("Data error:",e)
            return []
        finally:
            cursor.close()
            connection.close()       
    def cspend_dao(self,i):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q1="select count(*),ifnull(sum(GRAND_TOTAL),0) from SALES where CUSTOMER_ID=%s"
        try:
            cursor.execute(q1,(i,))
            bills=cursor.fetchone()
            return bills[0],bills[1]
        except Exception as e:
            print("data error:",e)
            return 0,0
        finally:
            cursor.close()
            connection.close()        