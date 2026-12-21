from models.product import Product
from database.connection import Database
class Productdao:




    def get_uid_dao(self):
            db=Database()
            connection=db.connect()
            cursor=connection.cursor()
            q="select ifnull(max(PRODUCT_ID),0) from PRODUCTS"
            try:
                cursor.execute(q)
                data=cursor.fetchone()
                return "DM-P"+str(1001+data[0])
            except Exception as e:
                print("data error:",e)
                return None
            finally:
                cursor.close()
                connection.close()


    def insert_product_dao(self,data):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''insert into PRODUCTS(PRODUCT_UID, PRODUCT_NAME, CATEGORY_ID,PURCHASE_PRICE, SELLING_PRICE, STOCK_QUANTITY,
         MINIMUM_STOCK, EXPIRY_DATE, STATUS) values (%s,%s,%s,%s,%s,%s,%s,%s,'ACTIVE')'''
        v=(data.product_uid,data.name,data.category_id, data.purchase_price, data.selling_price,
           data.stock_quantity, data.minimum_stock, data.expiry_date)
        
        try:
            cursor.execute(q,v)
            connection.commit()
            return True
        except Exception as e:
                connection.rollback()
                print("Database Error:", e)
                return False
        finally:
            cursor.close()
            connection.close()
    def display_product_dao(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q="select p.PRODUCT_UID,p.PRODUCT_NAME,c.CATEGORY_NAME,p.PURCHASE_PRICE,p.SELLING_PRICE,p.STOCK_QUANTITY,p.STATUS from PRODUCTS as p join CATEGORIES as c on p.CATEGORY_ID = c.CATEGORY_ID"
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

    def search_product_dao(self,t):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        like = "%"+t+"%"
        q='''SELECT p.PRODUCT_UID, p.PRODUCT_NAME,c.CATEGORY_NAME, p.PURCHASE_PRICE, p.SELLING_PRICE,p.STOCK_QUANTITY, p.STATUS FROM PRODUCTS p
        JOIN CATEGORIES c ON p.CATEGORY_ID = c.CATEGORY_ID
        WHERE p.PRODUCT_UID LIKE %s OR p.PRODUCT_NAME LIKE %s ORDER BY p.PRODUCT_ID'''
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
    def find_by_uid(self, uid):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''SELECT p.PRODUCT_ID, p.PRODUCT_UID,p.PRODUCT_NAME, c.CATEGORY_NAME,p.PURCHASE_PRICE, p.SELLING_PRICE,p.STOCK_QUANTITY, p.MINIMUM_STOCK,
        p.EXPIRY_DATE, p.STATUS, c.GST_PERCENT,p.CATEGORY_ID FROM PRODUCTS p
        JOIN CATEGORIES c ON p.CATEGORY_ID = c.CATEGORY_ID WHERE p.PRODUCT_UID = %s'''
        try:
            cursor.execute(q,(uid,))
            data=cursor.fetchall()
            return data
        except Exception as e:
             print("data error:",e)
             return []
        finally:
            cursor.close()
            connection.close()
    def update_details_dao(self, uid, n, c_id, min_stock, ex):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q='''UPDATE PRODUCTS SET PRODUCT_NAME=%s, CATEGORY_ID=%s,MINIMUM_STOCK=%s,EXPIRY_DATE=%s WHERE PRODUCT_UID=%s'''
        v = (n, c_id, min_stock, ex, uid)
        try:
            cursor.execute(q,v) 
            connection.commit()
            return cursor.rowcount
        except Exception as e:
            connection.rollback()
            print("data Error:",e)
            return-1
        finally:
            cursor.close()
            connection.close()
    
    def update_prices_dao(self, uid, p, s):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()     
        q="""UPDATE PRODUCTS SET PURCHASE_PRICE=%s,SELLING_PRICE=%s WHERE PRODUCT_UID=%s"""  
        v=(p,s,uid)
        try:
            cursor.execute(q,v)
            connection.commit()
            return cursor.rowcount
        except Exception as e:
            connection.rollback()
            print("data Error:",e)
            return-1
        finally:
            cursor.close()
            connection.close()
    def update_status_dao(self,u,s):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()  
        q='''UPDATE PRODUCTS SET STATUS=%s WHERE PRODUCT_UID=%s'''
        v=(s,u)
        try:
            cursor.execute(q,v)
            connection.commit()
            return cursor.rowcount
        except Exception as e:
            connection.rollback()
            print("data Error:",e)
            return-1
        finally:
            cursor.close()
            connection.close()
    def get_cat_dao(self):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()
        q="SELECT CATEGORY_ID, CATEGORY_NAME, GST_PERCENT FROM CATEGORIES ORDER BY CATEGORY_ID"
        try:
            cursor.execute(q)
            data=cursor.fetchall()
            return data
        except Exception as e:
            print("Database error:",e)
            return[]
        finally:
            cursor.close()
            connection.close()
    def add_cat_dao(self,n,gst):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()
        q="INSERT INTO CATEGORIES(CATEGORY_NAME, GST_PERCENT)  VALUES(%s,%s)"
        try:
            cursor.execute(q,(n,gst))
            connection.commit()
            return True
        except Exception as e:
            connection.rollback()
            print("data error:",e)
            return False
        finally:
            cursor.close()
            connection.close()