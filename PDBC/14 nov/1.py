'''ASSIGNMENT 1: ONLINE SHOPPING ORDER MANAGEMENT SYSTEM
======================================================

An online shopping company wants to manage customers, products, and orders
using Python Database Connectivity (PDBC).

Students must use Python mysql.connector and MySQL.


DATABASE TABLES
===============

TABLE 1: customer_order_pdbc
----------------------------
Column       Data Type
--------------------------------
customer_id  INT PRIMARY KEY
customer_name VARCHAR(60)
city         VARCHAR(40)
email        VARCHAR(80)

SAMPLE DATA
-----------
customer_id  customer_name  city       email
---------------------------------------------------------
1            Amit           Indore     amit@gmail.com
2            Priya          Bhopal     priya@gmail.com
3            Rahul          Indore     rahul@gmail.com
4            Neha           Ujjain     neha@gmail.com
5            Karan          Dewas      karan@gmail.com


TABLE 2: product_order_pdbc
---------------------------
Column       Data Type
--------------------------------
product_id   INT PRIMARY KEY
product_name VARCHAR(80)
category     VARCHAR(40)
price        DECIMAL(10,2)
stock        INT

product_id  product_name  category       price      stock
------------------------------------------------------------
101         Laptop        Electronics    55000.00   10
102         Mouse         Electronics      800.00   50
103         Keyboard      Electronics     1500.00   30
104         Notebook      Stationery       100.00  100
105         Monitor       Electronics    12000.00   15
106         Pen            Stationery        20.00  200


TABLE 3: customer_order_details
-------------------------------
Column       Data Type
--------------------------------
order_id     INT PRIMARY KEY
customer_id  INT
product_id   INT
quantity     INT
order_status VARCHAR(30)

Foreign keys:
customer_id references customer_order_pdbc(customer_id)
product_id references product_order_pdbc(product_id)

SAMPLE DATA
-----------
order_id  customer_id  product_id  quantity  order_status
------------------------------------------------------------
1001      1            101          1         Delivered
1002      1            102          2         Delivered
1003      2            103          1         Shipped
1004      3            105          2         Delivered
1005      3            104          5         Pending
1006      4            101          1         Pending
1007      5            106          10        Delivered


MENU
====

===== ONLINE SHOPPING ORDER MANAGEMENT =====
1. Add Customer
2. Add Product
3. Place Order
4. Display All Orders with Customer and Product Details
5. Search Customer by Name
6. Update Product Price
7. Update Order Status
8. Delete Order
9. Display Customer-wise Total Purchase Amount
10. Display Products Costing More Than Average Product Price
11. Display Customers Who Have Placed at Least One Order
12. Display Customers Who Have Not Placed Any Order
13. Exit

Enter your choice:


TASKS AND EXPECTED INPUT/OUTPUT
==============================

1. ADD CUSTOMER
---------------

INPUT
-----
Enter your choice: 1
Enter Customer ID: 6
Enter Customer Name: Anjali
Enter City: Indore
Enter Email: anjali@gmail.com

OUTPUT
------
Customer inserted successfully.


2. ADD PRODUCT
-------------

INPUT
-----
Enter your choice: 2
Enter Product ID: 107
Enter Product Name: Headphones
Enter Category: Electronics
Enter Price: 2500
Enter Stock: 25

OUTPUT
------
Product inserted successfully.


3. PLACE ORDER
--------------

INPUT
-----
Enter your choice: 3
Enter Order ID: 1008
Enter Customer ID: 6
Enter Product ID: 107
Enter Quantity: 2
Enter Order Status: Pending

OUTPUT
------
Order placed successfully.


4. DISPLAY ALL ORDERS USING INNER JOIN
--------------------------------------

REQUIRED OPERATION
------------------
Display order ID, customer name, product name, quantity, price,
calculated amount, and order status.

Calculated amount = quantity * price

EXPECTED OUTPUT
---------------
Order ID  Customer Name  Product Name  Quantity  Price     Amount    Status
----------------------------------------------------------------------------
1001      Amit           Laptop         1        55000.00  55000.00  Delivered
1002      Amit           Mouse          2          800.00   1600.00  Delivered
1003      Priya          Keyboard       1         1500.00   1500.00  Shipped
1004      Rahul          Monitor        2        12000.00  24000.00  Delivered
1005      Rahul          Notebook       5          100.00    500.00  Pending
1006      Neha           Laptop         1        55000.00  55000.00  Pending
1007      Karan          Pen            10          20.00    200.00  Delivered


5. SEARCH CUSTOMER USING LIKE
-----------------------------

INPUT
-----
Enter your choice: 5
Enter customer name to search: an

OUTPUT
------
Customer ID  Customer Name  City
-------------------------------------
1            Amit           Indore
5            Karan          Dewas

Note:
Use LIKE '%an%' in the SQL query.
The result may include names containing the entered text.


6. UPDATE PRODUCT PRICE
-----------------------

INPUT
-----
Enter your choice: 6
Enter Product ID: 102
Enter New Price: 900

OUTPUT
------
Product price updated successfully.


7. UPDATE ORDER STATUS
----------------------

INPUT
-----
Enter your choice: 7
Enter Order ID: 1005
Enter New Status: Delivered

OUTPUT
------
Order status updated successfully.


8. DELETE ORDER
---------------

INPUT
-----
Enter your choice: 8
Enter Order ID: 1007

OUTPUT
------
Order deleted successfully.


9. CUSTOMER-WISE TOTAL PURCHASE AMOUNT
--------------------------------------

REQUIRED SQL CONCEPTS
---------------------
INNER JOIN
GROUP BY
SUM()
ORDER BY

Required output columns:
Customer ID, Customer Name, Total Purchase Amount

EXPECTED OUTPUT
---------------
Customer ID  Customer Name  Total Purchase Amount
--------------------------------------------------
1            Amit           56600.00
2            Priya           1500.00
3            Rahul          24500.00
4            Neha           55000.00
5            Karan           200.00

Formula:
SUM(order_quantity * product_price)


10. PRODUCTS COSTING MORE THAN AVERAGE PRICE
--------------------------------------------

REQUIRED CONCEPT
----------------
Single-row subquery.

Question:
Display products whose price is greater than the average price
of all products.

EXPECTED OUTPUT
---------------
Product ID  Product Name  Price
-------------------------------------
101         Laptop         55000.00
105         Monitor        12000.00


11. CUSTOMERS WHO HAVE PLACED AT LEAST ONE ORDER
------------------------------------------------

REQUIRED CONCEPT
----------------
Subquery using IN or EXISTS.

Question:
Display customers who have placed at least one order.

EXPECTED OUTPUT
---------------
Customer ID  Customer Name
--------------------------
1            Amit
2            Priya
3            Rahul
4            Neha
5            Karan


12. CUSTOMERS WHO HAVE NOT PLACED ANY ORDER
-------------------------------------------

REQUIRED CONCEPT
----------------
LEFT JOIN with IS NULL
OR NOT EXISTS subquery.

Question:
Display customers who have never placed an order.

EXPECTED OUTPUT
---------------
Customer ID  Customer Name
--------------------------
6            Anjali

Note:
This output assumes customer 6 was inserted but has not placed an order.


13. FOREIGN KEY TEST
--------------------

Try to place an order with a customer ID that does not exist.

INPUT
-----
Enter your choice: 3
Enter Order ID: 1009
Enter Customer ID: 999
Enter Product ID: 101
Enter Quantity: 1
Enter Order Status: Pending

EXPECTED OUTPUT
---------------
Order could not be inserted because the customer ID
does not exist in the parent table.

Students should observe the foreign key constraint error.


14. MENU VALIDATION
-------------------

If the user enters an invalid menu choice:

INPUT
-----
Enter your choice: 20

OUTPUT
------
Invalid choice. Please try again.'''
import mysql.connector 
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Digvijay@12",
    database="assignments",
    autocommit=True
)
cursor=conn.cursor()
q="create table if not exists customer_order_pdbc (customer_id  INT PRIMARY KEY,customer_name VARCHAR(60),city VARCHAR(40),email VARCHAR(80))"
cursor.execute(q)

# q='''insert into  customer_order_pdbc values
# (1,'amit','indore','amit@gmail.com'),
# (2,'Priya','Bhopal','priya@gmail.com'),
# (3,'Rahul','Indore','rahul@gmail.com'),
# (4,'Neha','Ujjain','neha@gmail.com'),
# (5,'Karan','Dewas','karan@gmail.com')'''
# cursor.execute(q)
q="create table if not exists product_order_pdbc(product_id INT PRIMARY KEY,product_name VARCHAR(80),category VARCHAR(40),price DECIMAL(10,2),stock INT)"
cursor.execute(q)
# q='''insert into product_order_pdbc values
# (101,'Laptop','Electronics',55000.00,10),
# (102,'Mouse','Electronics',800.00,50),
# (103,'Keyboard','Electronics',1500.00,30),
# (104,'Notebook','Stationery',100.00,100),
# (105, 'Monitor','Electronics',12000.00,15),
# (106,'Pen','Stationery',20.00,200)
# '''
# cursor.execute(q)
q='''create table if not exists customer_order_details 
(order_id INT PRIMARY KEY,customer_id INT,product_id INT,quantity INT,order_status VARCHAR(30),
Foreign key (customer_id) references customer_order_pdbc(customer_id),
Foreign key (product_id) references product_order_pdbc(product_id))'''
cursor.execute(q)
# q='''insert into customer_order_details values
# (1001,1,101,1,'Delivered'),
# (1002,1,102,2,'Delivered'),
# (1003,2,103,1,'Shipped'),
# (1004,3,105,2,'Delivered'),
# (1005,3,104,5,'Pending'),
# (1006,4,101,1,'Pending'),
# (1007 ,5,106,10 ,'Delivered')

# '''
# cursor.execute(q)
class Shopping:
    def add_customer(self,data):
        try:
            q="insert into customer_order_pdbc values(%s,%s,%s,%s)"
            cursor.execute(q,data)
            print("Customer inserted successfully.")
        except  mysql.connector.Error as e:
            print("Error:",e)
    def add_product(self,data):
        try :
            q="insert into product_order_pdbc values(%s,%s,%s,%s,%s)"
            cursor.execute(q,data)
            print("Product inserted successfully.")
        except mysql.connector.IntegrityError:
            print("Order could not be inserted because the customer ID does not exist in the parent table.")
    def place_order(self,data):
        try:
            q="insert into customer_order_details values(%s,%s,%s,%s,%s)"
            cursor.execute(q,data)
            print("Order placed successfully.")
        except mysql.connector.Error as e:
            print("error",e)
    def display_order(self):
        q='''select order_id  ,customer_name,product_name,Quantity,price,(quantity*price) as calculated_amount , order_status from customer_order_pdbc as c join customer_order_details as co on c.customer_id=co.customer_id join product_order_pdbc as p on p.product_id=co.product_id'''
        cursor.execute(q)
        data=cursor.fetchall()
        for i in data:
            print(i)
    def search(self,name):
        q="select Customer_id,Customer_name,city from customer_order_pdbc where Customer_name like %s "
        cursor.execute(q,("%"+name+"%",))
        data=cursor.fetchall()
        for i in data:
            print(i)
    def update_product(self,data):
        q="update product_order_pdbc set price=%s where product_id=%s"
        cursor.execute(q,data)
        if cursor.rowcount>0:
            print("Product price updated successfully.")
        else:
            print("p_id not found")
    def update_order(self,data):
        q="update customer_order_details set status=%s where order_id=%s"
        cursor.execute(q,data)
        if cursor.rowcount>0:
            print(" Order status updated successfully.")
        else:
            print("o_id not found")
    def delete_order(self,id):
        q="delete from customer_order_details where order_id=%s"
        cursor.execute(q,(id,))
        if cursor.rowcount>0:
            print("Order deleted successfully.")
        else:
            print("o_id not found")
    def display_customer(self):
        q="select customer_id,customer_name,sum(quantity*price) as total_purchase_amount from customer_order_pdbc as c join customer_order_details as co on c.customer_id=co.customer_id join product_order_pdbc as p on p.product_id=co.product_id group by customer_name,customer_id order by customer_id "
        cursor.execute(q)
        data=cursor.fetchall()
        for i in data:
            print(i)
    def display_product(self):
        q="select product_id,product_name,price from product_order_pdbc where price>(select avg(price) from product_order_pdbc)"
        cursor.execute(q)
        data=cursor.fetchall()
        for i in data:
            print(i)
    def display_onecus(self):
        q="select customer_id,customer_name from customer_order_pdbc where customer_id in (select customer_id from customer_order_details)"# group by customer_id having count(*)>=1
        cursor.execute(q)
        data=cursor.fetchall()
        for i in data:
            print(i)
    def display_notorder(self):
        q="select customer_id,customer_name from customer_order_pdbc as c left join customer_order_details as co on co.customer_id=c.customer_id where co.customer_id is null"
        cursor.execute(q)
        data=cursor.fetchall()
        for i in data:
            print(i)
s=Shopping()
while True:
    print('''MENU
====

===== ONLINE SHOPPING ORDER MANAGEMENT =====
1. Add Customer
2. Add Product
3. Place Order
4. Display All Orders with Customer and Product Details
5. Search Customer by Name
6. Update Product Price
7. Update Order Status
8. Delete Order
9. Display Customer-wise Total Purchase Amount
10. Display Products Costing More Than Average Product Price
11. Display Customers Who Have Placed at Least One Order
12. Display Customers Who Have Not Placed Any Order
13. Exit''')
    n=input("Enter your choice: ")
    match n:
        case "1":
            print("1. Add Customer")
            id=int(input("Enter Customer ID: "))
            name=input("Enter Customer Name: ")
            city=input("Enter City: ")
            email=input("Enter Email: ")
            data=(id,name,city,email)

            s.add_customer(data)
        case "2":
            id=int(input("Enter Product ID: "))
            name=input("Enter Product Name: ")
            cat=input("Enter Category: ")
            price=float(input("Enter Price: "))
            if price>0:
                pass
            else:
                print("Price must be greater than zero")
            stock=int(input("Enter Stock: "))
            data=(id,name,cat,price,stock)

            s.add_product(data)
        case "3":
            id=int(input("Enter Order ID: "))
            c_id=int(input("Enter Customer ID: "))
            p_id=int(input("Enter Product ID: "))
            quantity=int(input("Enter Quantity: "))
            status=input("Enter Order Status: ")
            data=(id,c_id,p_id,quantity,status)

            s.place_order(data)
        case "4":

            s.display_order()
        case "5":
            name=input("Enter customer name to search: ")

            s.search(name)
        case "6":
            id=int(input("Enter Product ID: "))
            price=float(input("Enter New Price: "))
            data=(price,id)
            s.update_product(data)
        case "7":
            id=int(input("Enter Order ID: "))
            status=input("Enter New Status: ")
            data=(status,id)
            s.update_order(data)
        case "8":
            id=int(input("Enter Order ID: "))
            s.delete_order(id)
        case "9":
            s.display_customer()
        case "10":
            s.display_product()
        case "11":
            s.display_onecus()
        case "12":
            s.display_notorder()
        case "13":
            print("thankyou for visiting...")
            break
        case _:
            print("invalid choice")
cursor.close()
conn.close()