# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()
# cursor.execute("insert into dbemp1 values (1,'deep',4303)");
# conn.commit()
# print("inserted successfully")
# cursor.close()
# conn.close()
# # select * from dbemp1;
# # +----+------+---------+
# # | id | name | salary  |
# # +----+------+---------+
# # |  1 | deep | 4303.00 |
# # +----+------+---------+
# # 1 row in set (0.00 sec)



# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()
# query="insert into dbemp1 (id,name,salary) values (%s,%s,%s)"
# data=[(102,"rash",4859),(103,"kata",42243),(104,"vit",90924)]

# cursor.executemany(query,data)
# conn.commit()
# print("inserted successfully")
# cursor.close()
# conn.close()
#program started
#inserted successfully

'''select * from dbemp1;
+-----+------+----------+
| id  | name | salary   |
+-----+------+----------+
|   1 | deep |  4303.00 |
| 102 | rash |  4859.00 |
| 103 | kata | 42243.00 |
| 104 | vit  | 90924.00 |
+-----+------+----------+
4 rows in set (0.00 sec)'''



# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()
# query="insert into dbemp1 (id,name,salary) values (%s,%s,%s)"
# n=int(input("enter the no of records"))

# data=[]
# for i in range(n):
#     print("enter details")
#     e=int(input("enter id"))
#     n=input("enter name")
#     sa=float(input("enter the salary"))
#     data.append((e,n,sa))

# cursor.executemany(query,data)
# conn.commit()
# print("inserted successfully")
# cursor.close()
# conn.close()

# # program started
# # enter the no of records2
# # enter details
# # enter id107
# # enter nameaman
# # enter the salary25425
# # enter details
# # enter id108
# # enter namekp
# # enter the salary58952
# # inserted successfully
# # select * from dbemp1;
# # +-----+------+----------+
# # | id  | name | salary   |
# # +-----+------+----------+
# # |   1 | deep |  4303.00 |
# # | 102 | rash |  4859.00 |
# # | 103 | kata | 42243.00 |
# # | 104 | vit  | 90924.00 |
# # | 107 | aman | 25425.00 |
# # | 108 | kp   | 58952.00 |
# # +-----+------+----------+
# # 6 rows in set (0.00 sec)






# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()

# cursor.execute("select * from dbemp1")
# print("getting data from cusor")
# print(cursor.fetchone())
# print(cursor.fetchone())

# print("done")

# conn.close()
# # program started
# # getting data from cusor
# # (1, 'deep', Decimal('4303.00'))
# # (31, 'wfw', Decimal('5215.00'))
# # done








# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()

# cursor.execute("select * from dbemp1")
# print("getting data from cusor")
# print(cursor.fetchall())
# print("done")

# conn.close()

# # program started
# # getting data from cusor
# # [(1, 'deep', Decimal('4303.00')), (31, 'wfw', Decimal('5215.00')), (102, 'rash', Decimal('4859.00')), (103, 'kata', Decimal('42243.00')), (104, 'vit', Decimal('90924.00')), (107, 'aman', Decimal('25425.00')), (108, 'kp', Decimal('58952.00'))]
# # done



# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()

# cursor.execute("select * from dbemp1")
# print("getting data from cusor")
# print(cursor.fetchmany(15))
# print("done")

# conn.close()

# # agar (many ke andar 3 diya toh program started
# # getting data from cusor
# # [(1, 'deep', Decimal('4303.00')), (31, 'wfw', Decimal('5215.00')), (102, 'rash', Decimal('4859.00'))]
# # done)

# # program started
# # getting data from cusor
# # [(1, 'deep', Decimal('4303.00'))]
# # done

# #agar jitni row hai usse zaydada size denge toh sari rows de dega error nahi dega  
# # program started
# # getting data from cusor
# # [(1, 'deep', Decimal('4303.00')), (31, 'wfw', Decimal('5215.00')), (102, 'rash', Decimal('4859.00')), (103, 'kata', Decimal('42243.00')), (104, 'vit', Decimal('90924.00')), (107, 'aman', Decimal('25425.00')), (108, 'kp', Decimal('58952.00'))]
# # done




# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()

# cursor.execute("select * from dbemp1")
# print("getting data from cusor")
# for row in cursor:
#     print(row)
# print("done")

# conn.close()

# # program started
# # getting data from cusor
# # (1, 'deep', Decimal('4303.00'))
# # (31, 'wfw', Decimal('5215.00'))
# # (102, 'rash', Decimal('4859.00'))
# # (103, 'kata', Decimal('42243.00'))
# # (104, 'vit', Decimal('90924.00'))
# # (107, 'aman', Decimal('25425.00'))
# # (108, 'kp', Decimal('58952.00'))
# # done




# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()

# cursor.execute("select * from dbemp1")
# row=cursor.fetchone()
# print(row[0],"and",row[1])
# print("done")
# conn.close()

# # program started
# # 1 and deep
# # done



# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor(dictionary=True)

# cursor.execute("select * from dbemp1")

# row=cursor.fetchone()
# print(row)
# print(row["name"])
# print("done")
# conn.close()

# # {'id': 1, 'name': 'deep', 'salary': Decimal('4303.00')}
# # deep
# # done




# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()

# cursor.execute("select * from dbemp1 where salary>70000")

# for i in cursor:
#     print(i)
# print("done")
# conn.close()
# # program started
# # (104, 'vit', Decimal('90924.00'))
# # done




# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()

# cursor.execute("select * from dbemp1")
# rows=cursor.fetchall()
# print("len is ",len(rows))

# print("done")
# conn.close()
# # program started
# # len is  7
# # done





# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()
# name=input("enter the name")
# q="SELECT * FROM dbemp1 WHERE name = '"+name+"'"
# cursor.execute(q)
# rows=cursor.fetchall()
# print(rows)

# print("done")
# conn.close()

# # program started
# # enter the namede
# # []
# # done
# # PS D:\infobeans\PDBC\13 nov> & 'C:\Users\admin\AppData\Local\Programs\Python\Python313\python.exe' '"d:/infobeans/PDBC/13 nov/classwork.py"'
# # program started
# # enter the namedeep
# # [(1, 'deep', Decimal('4303.00'))]
# # done






# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()
# name=input("enter the name")
# q="SELECT * FROM dbemp1 WHERE name ='' or '1'='1' "
# cursor.execute(q)
# rows=cursor.fetchall()
# print(rows)

# print("done")
# conn.close()

# # program started
# # enter the namedeep
# # [(1, 'deep', Decimal('4303.00')), (31, 'wfw', Decimal('5215.00')), (102, 'rash', Decimal('4859.00')), (103, 'kata', Decimal('42243.00')), (104, 'vit', Decimal('90924.00')), (107, 'aman', Decimal('25425.00')), (108, 'kp', Decimal('58952.00'))]
# # done


# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()
# name=input("enter the name")
# q="SELECT * FROM dbemp1 WHERE name =%s "
# cursor.execute(q,(name,))
# rows=cursor.fetchall()
# print(rows)

# print("done")
# conn.close()


# # program started
# # enter the namedeep
# # [(1, 'deep', Decimal('4303.00'))]
# # done





# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()
# name=input("enter the name")
# salary=float(input("enter the salary"))
# q="SELECT * FROM dbemp1 WHERE name =%s and salary>%s"
# cursor.execute(q,(name,salary))
# rows=cursor.fetchall()
# print(rows)

# print("done")
# conn.close()


# # program started
# # enter the nameaman
# # enter the salary53
# # [(107, 'aman', Decimal('25425.00'))]
# # done




# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()
# id=int(input("enter id"))
# name=input("enter the name")
# salary=float(input("enter the salary"))

# q="insert into dbemp1 values (%s,%s,%s)"
# cursor.execute(q,(id,name,salary))

# conn.commit()
# print("done")
# conn.close()

# # enter id109
# # enter the namehfuwh
# # enter the salary34891
# # done
# #  select * from dbemp1;
# # +-----+-------+----------+
# # | id  | name  | salary   |
# # +-----+-------+----------+
# # |   1 | deep  |  4303.00 |
# # |  31 | wfw   |  5215.00 |
# # | 102 | rash  |  4859.00 |
# # | 103 | kata  | 42243.00 |
# # | 104 | vit   | 90924.00 |
# # | 107 | aman  | 25425.00 |
# # | 108 | kp    | 58952.00 |
# # | 109 | hfuwh | 34891.00 |
# # +-----+-------+----------+
# # 8 rows in set (0.00 sec)



# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()
# id=int(input("enter id"))
# salary=float(input("enter the salary"))

# q="update dbemp1 set salary= %s where id = %s"
# cursor.execute(q,(salary,id))

# conn.commit()
# print("done")
# conn.close()

# #program started
# #enter id1
# # enter the salary1000
# # done

# # select * from dbemp1;
# # +-----+-------+----------+
# # | id  | name  | salary   |
# # +-----+-------+----------+
# # |   1 | deep  |  1000.00 |







# import mysql.connector
# print("program started")#program started

# conn=mysql.connector.connect(
#     host="localhost",
#     port = 3306,
#     user ="root",
#     password="Digvijay@12",
#     database="batch19"
#     )

# cursor=conn.cursor()
# P=input("enter PATTERN")


# q="select * from dbemp1  where name like %s"
# cursor.execute(q,(P+"%",))
# for i in cursor:
#     print(i)
# conn.commit()
# print("done")
# conn.close()


# # program started
# # enter PATTERNk
# # (103, 'kata', Decimal('42243.00'))
# # (108, 'kp', Decimal('58952.00'))
# # done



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
a=int(input("enter the id you want to find"))
b=int(input("enter the id you want to find"))
c=int(input("enter the id you want to find"))


q="select * from dbemp1  where ID IN(%s,%s,%s)"
cursor.execute(q,(a,b,c))
for i in cursor:
    print(i)
conn.commit()
print("done")
conn.close()


# program started
# enter the id you want to find102
# enter the id you want to find103
# enter the id you want to find104
# (102, 'rash', Decimal('4859.00'))
# (103, 'kata', Decimal('42243.00'))
# (104, 'vit', Decimal('90924.00'))
# done