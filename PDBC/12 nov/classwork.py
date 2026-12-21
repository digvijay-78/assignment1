import mysql.connector
print("program started")#program started

try :
    conn=mysql.connector.connect(
        host="localhost",
        port = 3306,
        user ="root",
        password="D",
        database="b"
        )
    if conn.is_connected():

        print("connected to database success dull ")#program started
    #connected to database success dull 
except Exception as e:
    print("my sql error")
finally :
        print("connection closed")
print("done")
# program started
# my sql error
# connection closed
# done


import mysql.connector
print("program started")#program started

conn=mysql.connector.connect(
    host="localhost",
    port = 3306,
    user ="root",
    password="Digvijay@12",
    database="batch19"
    )

cursor=conn.cursor()
cursor.execute("create table dbemp1 (id int primary key auto_increment,name varchar(20),salary decimal (10,2))")
print("table created")
cursor.close()
conn.close()
#program started
#table created