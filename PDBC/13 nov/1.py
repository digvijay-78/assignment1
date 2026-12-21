'''
ASSIGNMENT 1: STUDENT MANAGEMENT SYSTEM
=======================================
-------
A coaching institute wants to manage student records
 using
Python Database Connectivity (PDBC).
TABLE STRUCTURE
===============
Table Name: student_pdbc
Column       Data Type
--------------------------------
sid          INT PRIMARY KEY
sname        VARCHAR(50)
course       VARCHAR(50)
fees         DECIMAL(10,2)
city         VARCHAR(30)


SAMPLE DATA
===========

sid   sname    course    fees       city
------------------------------------------------
101   Amit     Python    15000.00   Indore
102   Priya    Java      18000.00   Bhopal
103   Rahul    Python    15000.00   Indore
104   Neha     Java      18000.00   Ujjain
105   Karan    MERN      20000.00   Indore


MENU
====

===== STUDENT MANAGEMENT SYSTEM =====
1. Add Student
2. Display All Students
3. Search Student by Name
4. Update Student Fees
5. Delete Student
6. Exit

Enter your choice:


TASK 1: ADD STUDENT
===================

INPUT
-----
Enter your choice: 1
Enter Student ID: 106
Enter Student Name: Anjali
Enter Course: Python
Enter Fees: 15000
Enter City: Dewas

OUTPUT
------
Student inserted successfully.


TASK 2: DISPLAY ALL STUDENTS
============================

INPUT
-----
Enter your choice: 2

OUTPUT
------
ID    Name      Course    Fees       City
------------------------------------------------
101   Amit      Python    15000.00   Indore
102   Priya     Java      18000.00   Bhopal
103   Rahul     Python    15000.00   Indore
104   Neha      Java      18000.00   Ujjain
105   Karan     MERN      20000.00   Indore
106   Anjali    Python    15000.00   Dewas


TASK 3: SEARCH STUDENT BY NAME USING LIKE
=========================================

INPUT
-----
Enter your choice: 3
Enter name to search: an

OUTPUT
------
Matching students:

ID    Name      Course    Fees       City
------------------------------------------------
105   Karan     MERN      20000.00   Indore
106   Anjali    Python    15000.00   Dewas

NOTE
----
Use a parameterized query with:
WHERE sname LIKE %s

Pass the search pattern:
'%' + search_name + '%'


TASK 4: UPDATE STUDENT FEES
===========================

INPUT
-----
Enter your choice: 4
Enter Student ID: 101
Enter New Fees: 17000

OUTPUT
------
Student fees updated successfully.


TASK 5: DELETE STUDENT
======================

INPUT
-----
Enter your choice: 5
Enter Student ID: 104

OUTPUT
------
Student deleted successfully.


TASK 6: EXIT
============

INPUT
-----
Enter your choice: 6

OUTPUT
------
Thank you for using Student Management System.

'''
import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="Digvijay@12",
    database="assignments"
)
cursor=conn.cursor()

class Student:
    def add(self,data):
        q="insert into student_pdbc VALUES (%s,%s,%s,%s,%s)"
        cursor.execute(q,data)
        conn.commit()
        print("Student inserted successfully.")
    def display(self):
        q="select * from student_pdbc "
        cursor.execute(q)
        print(cursor.fetchall())

    def search(self,a):
        q="select * from student_pdbc where sname like %s "
        cursor.execute(q,("%"+a+"%",))
        for i in cursor:
            print(i)
    def update(self,data):
        q="update student_pdbc set fees=%s where sid= %s "
        cursor.execute(q,data)
        conn.commit()
        print("Student fees updated successfully.")
    def delete(self,id):
        self.id=id
        q="delete from student_pdbc  where sid=%s"
        cursor.execute(q,(self.id,))
        conn.commit()
        print("Student deleted successfully.")

while True:
    print('''===== STUDENT MANAGEMENT SYSTEM =====
1. Add Student
2. Display All Students
3. Search Student by Name
4. Update Student Fees
5. Delete Student
6. Exit''')
    n=int(input("enter your choice"))
    match n:
        case 1:
            id=int(input("Enter Student ID:"))
            name=input("Enter Student Name:")
            course=input("Enter Course:")
            fee=float(input("Enter Fees:"))
            city=input("Enter City:")
            data=(id,name,course,fee,city)
            child=Student()
            child.add(data)
        case 2:
            child=Student()
            child.display()
        case 3:
            a=input("Enter name to search:")
            child=Student()
            child.search(a)
        case 4:
            id=int(input("Enter Student ID:"))
            n_fee=float( input("Enter New Fees: "))
            data=(n_fee,id)
            child=Student()
            child.update(data)
        case 5:
            id=int(input("Enter Student ID:"))
            child=Student()
            child.delete(id)
        case 6:
            print("Thank you for using Student Management System.")
            break
cursor.close()
conn.close()