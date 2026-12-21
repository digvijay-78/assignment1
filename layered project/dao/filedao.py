
from datetime import date,timedelta
from database.connection import Database
from models.product import Product
class FileDao:
    def create_table(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()

        q1='''CREATE TABLE IF NOT EXISTS CATEGORIES(CATEGORY_ID INT PRIMARY KEY AUTO_INCREMENT,
        CATEGORY_NAME VARCHAR(100) UNIQUE,GST_PERCENT DECIMAL(5,2)
        )'''

        q2='''CREATE TABLE IF NOT EXISTS PRODUCTS(
        PRODUCT_ID INT PRIMARY KEY AUTO_INCREMENT,PRODUCT_UID VARCHAR(30) UNIQUE,
        PRODUCT_NAME VARCHAR(100),CATEGORY_ID INT,
        PURCHASE_PRICE DECIMAL(10,2),SELLING_PRICE DECIMAL(10,2),STOCK_QUANTITY INT,MINIMUM_STOCK INT,EXPIRY_DATE DATE,
        STATUS VARCHAR(20),FOREIGN KEY(CATEGORY_ID) REFERENCES CATEGORIES(CATEGORY_ID))'''

        q3='''CREATE TABLE IF NOT EXISTS CUSTOMERS(CUSTOMER_ID INT PRIMARY KEY AUTO_INCREMENT,
        CUSTOMER_NAME VARCHAR(100),PHONE VARCHAR(15) UNIQUE,ADDRESS VARCHAR(255))'''

        q4='''CREATE TABLE IF NOT EXISTS STAFF(STAFF_ID INT PRIMARY KEY AUTO_INCREMENT,STAFF_NAME VARCHAR(100),
        PHONE VARCHAR(15) UNIQUE,ROLE VARCHAR(50),SALARY DECIMAL(10,2),STATUS VARCHAR(20),PIN VARCHAR(10))'''

        q6='''CREATE TABLE IF NOT EXISTS PURCHASES(PURCHASE_ID INT PRIMARY KEY AUTO_INCREMENT,
        STAFF_ID INT,PURCHASE_DATE DATETIME,TOTAL_AMOUNT DECIMAL(10,2),
        FOREIGN KEY(STAFF_ID) REFERENCES STAFF(STAFF_ID))'''

        q7='''CREATE TABLE IF NOT EXISTS PURCHASE_ITEMS(
        PURCHASE_ITEM_ID INT PRIMARY KEY AUTO_INCREMENT,PURCHASE_ID INT,PRODUCT_ID INT,QUANTITY INT,
        PURCHASE_PRICE DECIMAL(10,2),TOTAL_AMOUNT DECIMAL(10,2),FOREIGN KEY(PURCHASE_ID) REFERENCES PURCHASES(PURCHASE_ID),
        FOREIGN KEY(PRODUCT_ID) REFERENCES PRODUCTS(PRODUCT_ID)
        )'''

        q8='''CREATE TABLE IF NOT EXISTS SALES(
        SALE_ID INT PRIMARY KEY AUTO_INCREMENT,BILL_NUMBER VARCHAR(30) UNIQUE,CUSTOMER_ID INT,STAFF_ID INT,
        SALE_DATE DATETIME,SUBTOTAL DECIMAL(10,2),DISCOUNT DECIMAL(10,2),
        TAX_AMOUNT DECIMAL(10,2),GRAND_TOTAL DECIMAL(10,2),PAYMENT_METHOD VARCHAR(20),
        FOREIGN KEY(CUSTOMER_ID) REFERENCES CUSTOMERS(CUSTOMER_ID),
        FOREIGN KEY(STAFF_ID) REFERENCES STAFF(STAFF_ID))'''

        q9='''CREATE TABLE IF NOT EXISTS SALE_ITEMS(
        SALE_ITEM_ID INT PRIMARY KEY AUTO_INCREMENT,SALE_ID INT,PRODUCT_ID INT,QUANTITY INT,
        UNIT_PRICE DECIMAL(10,2),DISCOUNT DECIMAL(10,2),  TOTAL_AMOUNT DECIMAL(10,2),COST_PRICE DECIMAL(10,2),GST_PERCENT DECIMAL(5,2),
        FOREIGN KEY(SALE_ID) REFERENCES SALES(SALE_ID),
        FOREIGN KEY(PRODUCT_ID) REFERENCES PRODUCTS(PRODUCT_ID)
        )'''
        q12 = '''CREATE TABLE IF NOT EXISTS ATTENDANCE(
        ATTENDANCE_ID INT PRIMARY KEY AUTO_INCREMENT,STAFF_ID INT,ATT_DATE DATE,STATUS VARCHAR(10),
        UNIQUE(STAFF_ID,ATT_DATE),FOREIGN KEY(STAFF_ID) REFERENCES STAFF(STAFF_ID))'''

        q13 = '''CREATE TABLE IF NOT EXISTS STOCK_ADJUSTMENTS(
        ADJUSTMENT_ID INT PRIMARY KEY AUTO_INCREMENT,PRODUCT_ID INT,ADJUST_TYPE VARCHAR(10),
        QUANTITY INT,REASON VARCHAR(255),STAFF_ID INT,ADJUST_DATE DATETIME,
        FOREIGN KEY(PRODUCT_ID) REFERENCES PRODUCTS(PRODUCT_ID),
        FOREIGN KEY(STAFF_ID) REFERENCES STAFF(STAFF_ID))'''
        q = [q1,q2,q3,q4,q6,q7,q8,q9,q12,q13]
        for i in q:
            cursor.execute(i)
        connection.commit()
        cursor.close()
        connection.close()
    def staff(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        try:
            q="select count(*) from STAFF"
            cursor.execute(q)
            data= cursor.fetchall()
            return data[0][0] >0
        except Exception as e:
            print("data error:",e)
            return False
        finally:
            cursor.close()
            connection.close()
    def insert_admin(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q="insert into STAFF(STAFF_NAME,PHONE,ROLE,SALARY,STATUS,PIN) values (%s,%s,%s,%s,%s,%s)"
        try:
            cursor.execute(q, ("Admin User", "9000000001", "Admin", 40000, "ACTIVE", "1234"))
            connection.commit()
            return cursor.rowcount
        except Exception as e:
            connection.rollback()
            print("data error:",e)
            return -1
        finally :
            cursor.close()
            connection.close()

    def product_empty(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        q=("select count(*) from PRODUCTS")
        try:
            cursor.execute(q)
            data=cursor.fetchone()
            return data[0] == 0        
        except Exception as e:
            print("data eorrr:",e)
            return False
        finally :
            cursor.close()
            connection.close()