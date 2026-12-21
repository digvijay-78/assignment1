from database.connection import Database
class Billingdao:
    def save_bill_dao(self,cid,sid,subtotal,discount,tax,grand,pay,items):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        try:
            cursor.execute("select ifnull(max(SALE_ID),0) from SALES")
            bill_no="BILL"+str(1001+cursor.fetchone()[0])
            cursor.execute("insert into SALES(BILL_NUMBER,CUSTOMER_ID,STAFF_ID,SALE_DATE,SUBTOTAL,DISCOUNT,TAX_AMOUNT,GRAND_TOTAL,PAYMENT_METHOD) values (%s,%s,%s,NOW(),%s,%s,%s,%s,%s)",(bill_no,cid,sid,subtotal,discount,tax,grand,pay))
            sale_id=cursor.lastrowid
            for i in items:
                pid,qty,price,disc,total,cost,gst=i
                cursor.execute("update PRODUCTS set STOCK_QUANTITY=STOCK_QUANTITY-%s where PRODUCT_ID=%s and STOCK_QUANTITY>=%s",(qty,pid,qty))
                if cursor.rowcount==0:
                    raise Exception("Not enough stock for product id "+str(pid))
                cursor.execute("insert into SALE_ITEMS(SALE_ID,PRODUCT_ID,QUANTITY,UNIT_PRICE,DISCOUNT,TOTAL_AMOUNT,COST_PRICE,GST_PERCENT) values (%s,%s,%s,%s,%s,%s,%s,%s)",(sale_id,pid,qty,price,disc,total,cost,gst))
            connection.commit()
            return bill_no
        except Exception as e:
            connection.rollback()
            print("Bill NOT saved (everything rolled back):",e)
            return None
        finally:
            cursor.close()
            connection.close()

    def header_dao(self,bill_no):
            db=Database()
            connection=db.connect()
            cursor=connection.cursor()
            q='''select s.SALE_ID,s.BILL_NUMBER,s.SALE_DATE,ifnull(c.CUSTOMER_NAME,'Walk-in Customer'),st.STAFF_NAME,s.SUBTOTAL,s.DISCOUNT,s.TAX_AMOUNT,s.GRAND_TOTAL,s.PAYMENT_METHOD from SALES s left join CUSTOMERS c on s.CUSTOMER_ID=c.CUSTOMER_ID left join STAFF st on s.STAFF_ID=st.STAFF_ID where s.BILL_NUMBER=%s'''
            try:
                cursor.execute(q,(bill_no,))
                data=cursor.fetchall()
                return data
            except Exception as e:
                print("data error:",e)
                return []
            finally:
                cursor.close()
                connection.close()
    def items_dao(self,sale_id):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select p.PRODUCT_UID,p.PRODUCT_NAME,si.QUANTITY,si.UNIT_PRICE,si.DISCOUNT,si.TOTAL_AMOUNT,si.GST_PERCENT from SALE_ITEMS si join PRODUCTS p on si.PRODUCT_ID=p.PRODUCT_ID where si.SALE_ID=%s'''
        try:
            cursor.execute(q,(sale_id,))
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("data error:",e)
            return []
        finally:
            cursor.close()
            connection.close()
    def bills_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select s.BILL_NUMBER,s.SALE_DATE,ifnull(c.CUSTOMER_NAME,'Walk-in'),st.STAFF_NAME,s.GRAND_TOTAL,s.PAYMENT_METHOD from SALES s left join CUSTOMERS c on s.CUSTOMER_ID=c.CUSTOMER_ID left join STAFF st on s.STAFF_ID=st.STAFF_ID order by s.SALE_ID desc limit 50'''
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
    def today_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select s.BILL_NUMBER,s.SALE_DATE,ifnull(c.CUSTOMER_NAME,'Walk-in'),st.STAFF_NAME,s.GRAND_TOTAL,s.PAYMENT_METHOD from SALES s left join CUSTOMERS c on s.CUSTOMER_ID=c.CUSTOMER_ID left join STAFF st on s.STAFF_ID=st.STAFF_ID where DATE(s.SALE_DATE)=CURDATE() order by s.SALE_ID desc'''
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
