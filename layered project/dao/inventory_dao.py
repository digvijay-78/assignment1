from database.connection import Database
class Inventorydao:
    def stock_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select p.PRODUCT_UID,p.PRODUCT_NAME,p.STOCK_QUANTITY,p.MINIMUM_STOCK,case when p.STOCK_QUANTITY=0 then 'OUT OF STOCK' when p.STOCK_QUANTITY<=p.MINIMUM_STOCK then 'LOW STOCK' else 'AVAILABLE' end from PRODUCTS p where p.STATUS='ACTIVE' order by p.PRODUCT_ID'''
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
    def low_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select p.PRODUCT_UID,p.PRODUCT_NAME,p.STOCK_QUANTITY,p.MINIMUM_STOCK,case when p.STOCK_QUANTITY=0 then 'OUT OF STOCK' when p.STOCK_QUANTITY<=p.MINIMUM_STOCK then 'LOW STOCK' else 'AVAILABLE' end from PRODUCTS p where p.STATUS='ACTIVE' and p.STOCK_QUANTITY<=p.MINIMUM_STOCK order by p.STOCK_QUANTITY'''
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
    def expiry_dao(self,days):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select PRODUCT_UID,PRODUCT_NAME,STOCK_QUANTITY,EXPIRY_DATE,DATEDIFF(EXPIRY_DATE,CURDATE()) from PRODUCTS where STATUS='ACTIVE' and EXPIRY_DATE is not null and EXPIRY_DATE<=DATE_ADD(CURDATE(),INTERVAL %s DAY) order by EXPIRY_DATE'''
        try:
            cursor.execute(q,(days,))
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("data error:",e)
            return []
        finally:
            cursor.close()
            connection.close()
    def list_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select a.ADJUSTMENT_ID,a.ADJUST_DATE,p.PRODUCT_UID,p.PRODUCT_NAME,a.ADJUST_TYPE,a.QUANTITY,a.REASON,s.STAFF_NAME from STOCK_ADJUSTMENTS a join PRODUCTS p on a.PRODUCT_ID=p.PRODUCT_ID left join STAFF s on a.STAFF_ID=s.STAFF_ID order by a.ADJUSTMENT_ID desc limit 50'''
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
    def adjust_dao(self,pid,t,qty,reason,sid):
        
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        try:
            if t=="INCREASE":
                cursor.execute("update PRODUCTS set STOCK_QUANTITY=STOCK_QUANTITY+%s where PRODUCT_ID=%s",(qty,pid))
            else:
                cursor.execute("update PRODUCTS set STOCK_QUANTITY=STOCK_QUANTITY-%s where PRODUCT_ID=%s and STOCK_QUANTITY>=%s",(qty,pid,qty))
                if cursor.rowcount==0:
                    raise Exception("Not enough stock to decrease.")
            cursor.execute("insert into STOCK_ADJUSTMENTS(PRODUCT_ID,ADJUST_TYPE,QUANTITY,REASON,STAFF_ID,ADJUST_DATE) values (%s,%s,%s,%s,%s,NOW())",(pid,t,qty,reason,sid))
            connection.commit()
            return True
        except Exception as e:
            connection.rollback()
            print("Stock not changed:",e)
            return False
        finally:
            cursor.close()
            connection.close()
