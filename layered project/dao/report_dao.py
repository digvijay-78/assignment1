from database.connection import Database
class Reportdao:
    def day_dao(self,start,end):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select DATE(SALE_DATE),count(*),sum(SUBTOTAL),sum(DISCOUNT),sum(TAX_AMOUNT),sum(GRAND_TOTAL) from SALES where DATE(SALE_DATE) between %s and %s group by DATE(SALE_DATE) order by 1'''
        try:
            cursor.execute(q,(start,end))
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("data error:",e)
            return []
        finally:
            cursor.close()
            connection.close()
    def high_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select p.PRODUCT_UID,p.PRODUCT_NAME,ifnull(sum(si.QUANTITY),0) as SOLD from PRODUCTS p left join SALE_ITEMS si on p.PRODUCT_ID=si.PRODUCT_ID where p.STATUS='ACTIVE' group by p.PRODUCT_ID,p.PRODUCT_UID,p.PRODUCT_NAME having SOLD>0 order by SOLD desc limit 5'''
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
    def low_sell_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select p.PRODUCT_UID,p.PRODUCT_NAME,ifnull(sum(si.QUANTITY),0) as SOLD from PRODUCTS p left join SALE_ITEMS si on p.PRODUCT_ID=si.PRODUCT_ID where p.STATUS='ACTIVE' group by p.PRODUCT_ID,p.PRODUCT_UID,p.PRODUCT_NAME order by SOLD asc limit 5'''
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
    def stock_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select count(*),ifnull(sum(STOCK_QUANTITY),0),ifnull(sum(STOCK_QUANTITY*PURCHASE_PRICE),0) from PRODUCTS where STATUS='ACTIVE' '''
        try:
            cursor.execute(q)
            data=cursor.fetchone()
            return data
        except Exception as e:
            print("data error:",e)
            return None
        finally:
            cursor.close()
            connection.close()
    def low_count_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select count(*) from PRODUCTS where STATUS='ACTIVE' and STOCK_QUANTITY<=MINIMUM_STOCK'''
        try:
            cursor.execute(q)
            data=cursor.fetchone()
            return data
        except Exception as e:
            print("data error:",e)
            return None
        finally:
            cursor.close()
            connection.close()
    def cat_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select c.CATEGORY_NAME,sum(si.QUANTITY),sum(si.TOTAL_AMOUNT) from SALE_ITEMS si join PRODUCTS p on si.PRODUCT_ID=p.PRODUCT_ID join CATEGORIES c on p.CATEGORY_ID=c.CATEGORY_ID group by c.CATEGORY_ID,c.CATEGORY_NAME order by 3 desc'''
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
    def cust_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select c.CUSTOMER_NAME,c.PHONE,count(s.SALE_ID),sum(s.GRAND_TOTAL) from SALES s join CUSTOMERS c on s.CUSTOMER_ID=c.CUSTOMER_ID group by c.CUSTOMER_ID,c.CUSTOMER_NAME,c.PHONE order by 4 desc limit 5'''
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
    def pay_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''select PAYMENT_METHOD,count(*),sum(GRAND_TOTAL) from SALES group by PAYMENT_METHOD order by 3 desc'''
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
    def profit_dao(self,start,end):
       
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q1="select ifnull(sum(si.TOTAL_AMOUNT),0),ifnull(sum(si.QUANTITY*si.COST_PRICE),0) from SALE_ITEMS si join SALES s on si.SALE_ID=s.SALE_ID where DATE(s.SALE_DATE) between %s and %s"
        try:
            cursor.execute(q1,(start,end))
            s=cursor.fetchone()
            
            
            return s[0],s[1]
        except Exception as e:
            print("data error:",e)
            return 0,0
        finally:
            cursor.close()
            connection.close()
