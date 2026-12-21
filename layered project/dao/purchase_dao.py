from database.connection import Database
class Purchasedao:
    def savep_dao(self,staff_id,i):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        try:
            t=0
            for x in i:
                t=t+x[1]*x[2]
            cursor.execute("insert into PURCHASES(STAFF_ID,PURCHASE_DATE,TOTAL_AMOUNT) values (%s,NOW(),%s)",(staff_id,round(t,2)))
            p_id=cursor.lastrowid
            for x in i:
                id,q,price,ex=x
                cursor.execute("insert into PURCHASE_ITEMS(PURCHASE_ID,PRODUCT_ID,QUANTITY,PURCHASE_PRICE,TOTAL_AMOUNT) values (%s,%s,%s,%s,%s)",(p_id,id,q,price,round(q*price,2)))
                cursor.execute("update PRODUCTS set STOCK_QUANTITY=STOCK_QUANTITY+%s,PURCHASE_PRICE=%s where PRODUCT_ID=%s",(q,price,id))
                if ex is not None:
                    cursor.execute("update PRODUCTS set EXPIRY_DATE=%s where PRODUCT_ID=%s",(ex,id))
            connection.commit()
            return p_id
        except Exception as e:
            connection.rollback()
            print("Purchase not saved:",e)
            return None
        finally:
            cursor.close()
            connection.close()
    def get_pur_all_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select pu.PURCHASE_ID,pu.PURCHASE_DATE,st.STAFF_NAME,pu.TOTAL_AMOUNT from PURCHASES pu left join STAFF st on pu.STAFF_ID=st.STAFF_ID order by pu.PURCHASE_ID desc limit 50'''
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
    def find_pur_dao(self,i):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select pu.PURCHASE_ID,pu.PURCHASE_DATE,st.STAFF_NAME,pu.TOTAL_AMOUNT from PURCHASES pu left join STAFF st on pu.STAFF_ID=st.STAFF_ID where pu.PURCHASE_ID=%s'''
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
    def item_purchase_dao(self,i):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select p.PRODUCT_UID,p.PRODUCT_NAME,pi.QUANTITY,pi.PURCHASE_PRICE,pi.TOTAL_AMOUNT from PURCHASE_ITEMS pi join PRODUCTS p on pi.PRODUCT_ID=p.PRODUCT_ID where pi.PURCHASE_ID=%s'''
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