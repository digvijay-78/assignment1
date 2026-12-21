'''
ASSIGNMENT 5: COMPANY DEPARTMENT AND EMPLOYEE ANALYSIS SYSTEM
===========================================================

A company wants to manage departments and employees.
The system should support employee CRUD operations and analytical
queries using joins, foreign keys, and subqueries.

CONCEPTS TO PRACTICE
--------------------
1. Primary key
2. Foreign key
3. INSERT, SELECT, UPDATE, DELETE
4. INNER JOIN
5. LEFT JOIN
6. SELF JOIN
7. GROUP BY
8. HAVING
9. Aggregate functions
10. Single-row subquery
11. Multi-row subquery
12. Correlated subquery
13. LIKE operator
14. Menu-driven PDBC program


DATABASE TABLES
===============

TABLE 1: department_pdbc
------------------------
Column       Data Type
--------------------------------
dept_id      INT PRIMARY KEY
dept_name    VARCHAR(50)
location     VARCHAR(40)

SAMPLE DATA
-----------
dept_id  dept_name    location
------------------------------------
1        IT           Indore
2        HR           Bhopal
3        Finance      Indore
4        Sales        Ujjain
5        Training     Dewas


TABLE 2: employee_pdbc
----------------------
Column       Data Type
--------------------------------
emp_id      INT PRIMARY KEY
emp_name    VARCHAR(60)
salary      DECIMAL(10,2)
job_title   VARCHAR(50)
dept_id     INT
manager_id  INT NULL

Foreign keys:
dept_id references department_pdbc(dept_id)
manager_id references employee_pdbc(emp_id)

SAMPLE DATA
-----------
emp_id  emp_name  salary    job_title          dept_id  manager_id
-------------------------------------------------------------------
101     Amit      70000.00  Developer           1        NULL
102     Priya     55000.00  Tester              1        101
103     Rahul     90000.00  Manager             1        NULL
104     Neha      45000.00  HR Executive        2        NULL
105     Karan     80000.00  Finance Manager     3        NULL
106     Anjali    50000.00  Accountant          3        105
107     Vijay     40000.00  Sales Executive     4        NULL
108     Pooja     60000.00  Trainer             5        NULL


MENU
====

===== COMPANY EMPLOYEE MANAGEMENT SYSTEM =====
1. Add Department
2. Add Employee
3. Display All Employees with Department
4. Search Employee by Name
5. Update Employee Salary
6. Update Employee Department
7. Delete Employee
8. Display Department-wise Employee Count
9. Display Department-wise Average Salary
10. Display Employees Earning More Than Average Salary
11. Display Employees Earning More Than Their Department Average
12. Display Employees Working in the IT Department
13. Display Departments Having More Than One Employee
14. Display Employee and Manager Names using Self Join
15. Display Departments with No Employees
16. Test Foreign Key Constraint
17. Exit

Enter your choice:


TASKS AND EXPECTED INPUT/OUTPUT
==============================

1. ADD DEPARTMENT
-----------------

INPUT
-----
Enter your choice: 1
Enter Department ID: 6
Enter Department Name: Research
Enter Location: Indore

OUTPUT
------
Department inserted successfully.


2. ADD EMPLOYEE
---------------

INPUT
-----
Enter your choice: 2
Enter Employee ID: 109
Enter Employee Name: Rohan
Enter Salary: 48000
Enter Job Title: Developer
Enter Department ID: 6
Enter Manager ID: 101

OUTPUT
------
Employee inserted successfully.


3. DISPLAY EMPLOYEES WITH DEPARTMENT USING INNER JOIN
------------------------------------------------------

REQUIRED OUTPUT COLUMNS
-----------------------
Employee ID
Employee Name
Job Title
Salary
Department Name
Location

EXPECTED OUTPUT
---------------
Emp ID  Employee Name  Job Title          Salary     Department
-------------------------------------------------------------------
101     Amit           Developer           70000.00   IT
102     Priya          Tester              55000.00   IT
103     Rahul          Manager             90000.00   IT
104     Neha           HR Executive        45000.00   HR
105     Karan          Finance Manager     80000.00   Finance
106     Anjali         Accountant          50000.00   Finance
107     Vijay          Sales Executive     40000.00   Sales
108     Pooja          Trainer             60000.00   Training


4. SEARCH EMPLOYEE BY NAME USING LIKE
-------------------------------------

INPUT
-----
Enter your choice: 4
Enter employee name to search: an

OUTPUT
------
Emp ID  Employee Name  Job Title       Salary
------------------------------------------------
101     Amit           Developer        70000.00
106     Anjali         Accountant       50000.00

Use:
WHERE emp_name LIKE '%an%'


5. UPDATE EMPLOYEE SALARY
-------------------------

INPUT
-----
Enter your choice: 5
Enter Employee ID: 102
Enter New Salary: 60000

OUTPUT
------
Employee salary updated successfully.


6. UPDATE EMPLOYEE DEPARTMENT
-----------------------------

INPUT
-----
Enter your choice: 6
Enter Employee ID: 107
Enter New Department ID: 5

OUTPUT
------
Employee department updated successfully.


7. DELETE EMPLOYEE
------------------

INPUT
-----
Enter your choice: 7
Enter Employee ID: 108

OUTPUT
------
Employee deleted successfully.


8. DEPARTMENT-WISE EMPLOYEE COUNT
---------------------------------

REQUIRED CONCEPTS
-----------------
INNER JOIN
GROUP BY
COUNT()

EXPECTED OUTPUT
---------------
Department  Employee Count
--------------------------
IT           3
HR           1
Finance      2
Sales        1
Training     1


9. DEPARTMENT-WISE AVERAGE SALARY
---------------------------------

REQUIRED CONCEPTS
-----------------
INNER JOIN
GROUP BY
AVG()

EXPECTED OUTPUT
---------------
Department  Average Salary
--------------------------
IT           71666.67
HR           45000.00
Finance      65000.00
Sales        40000.00
Training     60000.00


10. EMPLOYEES EARNING MORE THAN OVERALL AVERAGE SALARY
------------------------------------------------------

REQUIRED CONCEPT
----------------
Single-row subquery.

Question:
Display employees whose salary is greater than the average salary
of all employees.

EXPECTED OUTPUT
---------------
Emp ID  Employee Name  Salary
-----------------------------
101     Amit           70000.00
103     Rahul          90000.00
105     Karan          80000.00
108     Pooja          60000.00

Note:
The exact output changes if students update or delete records.


11. EMPLOYEES EARNING MORE THAN THEIR DEPARTMENT AVERAGE
--------------------------------------------------------

REQUIRED CONCEPT
----------------
Correlated subquery.

Question:
Display employees whose salary is greater than the average salary
of their own department.

EXPECTED OUTPUT
---------------
Emp ID  Employee Name  Department  Salary
------------------------------------------
103     Rahul          IT          90000.00
105     Karan          Finance     80000.00


12. EMPLOYEES WORKING IN IT DEPARTMENT
--------------------------------------

REQUIRED CONCEPT
----------------
Subquery returning one value.

Question:
Display all employees who work in the IT department.

EXPECTED OUTPUT
---------------
Emp ID  Employee Name  Salary
-----------------------------
101     Amit           70000.00
102     Priya          55000.00
103     Rahul          90000.00


13. DEPARTMENTS HAVING MORE THAN ONE EMPLOYEE
---------------------------------------------

REQUIRED CONCEPTS
-----------------
JOIN
GROUP BY
HAVING

EXPECTED OUTPUT
---------------
Department  Employee Count
--------------------------
IT           3
Finance      2


14. EMPLOYEE AND MANAGER NAMES USING SELF JOIN
----------------------------------------------

REQUIRED CONCEPT
----------------
Self join.

Question:
Display employee name and manager name.

EXPECTED OUTPUT
---------------
Employee Name  Manager Name
--------------------------
Priya          Amit
Anjali         Karan


15. DEPARTMENTS WITH NO EMPLOYEES
---------------------------------

REQUIRED CONCEPT
----------------
LEFT JOIN with IS NULL.

Question:
Display departments that do not have any employees.

EXPECTED OUTPUT
---------------
Department ID  Department Name
-----------------------------
6              Research

Note:
This output assumes department 6 was inserted and no employee
has yet been assigned to it.


16. FOREIGN KEY CONSTRAINT TEST
------------------------------

Try to insert an employee with a department ID that does not exist.

INPUT
-----
Enter your choice: 2
Enter Employee ID: 110
Enter Employee Name: Suresh
Enter Salary: 42000
Enter Job Title: Tester
Enter Department ID: 999
Enter Manager ID: 101

EXPECTED OUTPUT
---------------
Employee could not be inserted because the department ID
does not exist in the parent table.

Also test:
- Updating an employee to a non-existing department.
- Deleting a department that is referenced by employees.
- Inserting an employee with an invalid manager ID.'''

import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Digvijay@12",
    database="assignments",
    autocommit=True
)
cursor=conn.cursor()
q="create table if not exists department_pdbc (dept_id INT PRIMARY KEY ,dept_name VARCHAR(50),location     VARCHAR(40))"
cursor.execute(q)

# q = "insert into department_pdbc values (%s,%s,%s)"
# v = [
#     (1, "IT", "Indore"),
#     (2, "HR", "Bhopal"),
#     (3, "Finance", "Indore"),
#     (4, "Sales", "Ujjain"),
#     (5, "Training", "Dewas")
# ]
# cursor.executemany(q, v)
# print("Department data inserted successfully")

q='''create table if not exists employee_pdbc(
emp_id      INT PRIMARY KEY,
emp_name    VARCHAR(60),
salary      DECIMAL(10,2),
job_title   VARCHAR(50),
dept_id     INT,
manager_id  INT NULL,foreign key(dept_id) references department_pdbc(dept_id)
,foreign key(manager_id) references employee_pdbc(emp_id))'''
cursor.execute(q)

# q = "insert into employee_pdbc values (%s,%s,%s,%s,%s,%s)"
# v = [
#     (101, "Amit", 70000, "Developer", 1, None),
#     (103, "Rahul", 90000, "Manager", 1, None),
#     (104, "Neha", 45000, "HR Executive", 2, None),
#     (105, "Karan", 80000, "Finance Manager", 3, None),
#     (107, "Vijay", 40000, "Sales Executive", 4, None),
#     (108, "Pooja", 60000, "Trainer", 5, None),
#     (102, "Priya", 55000, "Tester", 1, 101),
#     (106, "Anjali", 50000, "Accountant", 3, 105)
# ]
# cursor.executemany(q, v)
# print("Employee data inserted successfully")

class Emp:
    def add_dep(self,data):
        try:
            q="insert into department_pdbc values(%s,%s,%s)"
            cursor.execute(q,data)
            print("Department inserted successfully.")
        except mysql.connector.Error as e:
            print("Error :",e)
    def add_emp(self,data):
        try:
            q="insert into employee_pdbc values(%s,%s,%s,%s,%s,%s)"
            cursor.execute(q,data)
            print("Employee inserted successfully.")
        except mysql.connector.Error as e:
            print("Error :",e)
    def display_emp_dep(self):
        q="select emp_id,emp_name,job_title,salary,dept_name from employee_pdbc as e join department_pdbc as d on d.dept_id=e.dept_id"
        cursor.execute(q)
        data=cursor.fetchall()
        for i in data:
            print(i)
    def search(self,name):
        q="select  emp_id,emp_name,job_title,salary  from employee_pdbc where emp_name like %s"
        cursor.execute(q,("%"+name+"%",))
        data=cursor.fetchall()
        for i in data:
            print(i)
    def update_salary(self,data):
        try:
            q="update employee_pdbc set salary=%s where emp_id=%s"
            cursor.execute(q,data)
            if cursor.rowcount>0:
                print("Employee salary updated successfully.")
            else:
                print("Employee ID not found")
        except mysql.connector.Error as e:
            print("Error :",e)
    def update_emp(self,data):
        try:
            q="update employee_pdbc set dept_id=%s where emp_id=%s"
            cursor.execute(q,data)
            print("Employee department updated successfully.")
        except mysql.connector.Error as e:
            print("Error :",e)  
        if cursor.rowcount>0:
            pass
        else:
            print("Employee ID not found")     
    def del_emp(self,id):
            q="delete from employee_pdbc where emp_id=%s"
            cursor.execute(q,(id,))
            if cursor.rowcount>0:
                print("Employee deleted successfully.")
            else:
                print("id not found")
    def count_emp(self):
            q="select dept_name,count(emp_id) as c from department_pdbc as d join employee_pdbc as e on d.dept_id=e.dept_id group by d.dept_id,d.dept_name"
            cursor.execute(q)
            data=cursor.fetchall()
            for i in data:
                print(i[0],i[1])
    def avg_salary(self):
        q='''select dept_name,avg(e.salary) as avg_salary from department_pdbc as d
        join employee_pdbc as e on d.dept_id=e.dept_id  group by d.dept_id,d.dept_name'''
        cursor.execute(q)
        data=cursor.fetchall()
        for i in data:
            print(i[0],i[1])
    def overall(self):
        q='''select emp_id , emp_name,salary  from employee_pdbc as e where salary>(select avg(salary) from employee_pdbc )'''
        cursor.execute(q)
        data=cursor.fetchall()
        for i in data:
            print(i[0],i[1],i[2])
    def dept_avg(self):
        q='''select emp_id ,emp_name ,dept_name ,salary from employee_pdbc as e join  department_pdbc as d
         on d.dept_id=e.dept_id 
          where salary > (select avg(salary) from employee_pdbc where  dept_id=e.dept_id) '''
        cursor.execute(q)
        data=cursor.fetchall()
        for i in data:
            print(i)
    def it_dept(self):
        q='''select emp_id ,emp_name ,salary from employee_pdbc as e 
        where dept_id=(select dept_id from department_pdbc where dept_name="it")'''
        cursor.execute(q)
        data=cursor.fetchall()
        for i in data:
            print(i)
    def having(self):
        q='''select dept_name,count(emp_id) from employee_pdbc as e join  department_pdbc as d
        on d.dept_id=e.dept_id
         group by d.dept_id,d.dept_name having count(*)>1 '''
        cursor.execute(q)
        data=cursor.fetchall()
        for i in data:
            print(i)
    def Emp_mag(self):
        q='''select e.emp_name,e2.emp_name as manager_name from employee_pdbc as e join employee_pdbc as e2 on e2.emp_id=e.manager_id'''
        cursor.execute(q)
        data=cursor.fetchall()
        for i in data:
            print(i) 
           
    def dept_zero(self):
        q='''select d.dept_id,d.dept_name from department_pdbc as d left join employee_pdbc as e on d.dept_id=e.dept_id where e.dept_id is null '''
        cursor.execute(q)
        data=cursor.fetchall()
        for i in data:
            print(i) 
    def test(self,data):
        try:
            q="insert into employee_pdbc values(%s,%s,%s,%s,%s,%s)"
            cursor.execute(q,data)
            print("Employee inserted successfully.")
        except mysql.connector.Error as e:
            print("Error :",e)
           
e=Emp()
while True:
    print('''MENU
====

===== COMPANY EMPLOYEE MANAGEMENT SYSTEM =====
1. Add Department
2. Add Employee
3. Display All Employees with Department
4. Search Employee by Name
5. Update Employee Salary
6. Update Employee Department
7. Delete Employee
8. Display Department-wise Employee Count
9. Display Department-wise Average Salary
10. Display Employees Earning More Than Average Salary
11. Display Employees Earning More Than Their Department Average
12. Display Employees Working in the IT Department
13. Display Departments Having More Than One Employee
14. Display Employee and Manager Names using Self Join
15. Display Departments with No Employees
16. Test Foreign Key Constraint
17. Exit''')
    n=input("Enter your choice: ")
    match n:
        case "1":
            print("1. Add Department")
            id=int(input("Enter Department ID: "))
            name=input("Enter Department Name: ")
            location=input("Enter Location: ")
            data=(id,name,location)
            e.add_dep(data)
        case "2":
            print("2. ADD EMPLOYEE")
            id=int(input("Enter Employee ID: "))
            name=input("Enter Employee Name: ")
            salary=float(input("Enter Salary: "))
            title=input("Enter Job Title: ")
            d_id= int(input("Enter Department ID: "))     
            m_id=input("Enter Manager ID: ")
            if m_id=="":
                m_id=None
            else:
                m_id=int(m_id)
            data=(id,name,salary,title,d_id,m_id)
            e.add_emp(data)
        case "3":
            print("DISPLAY EMPLOYEES WITH DEPARTMENT ")
            e.display_emp_dep()
        case "4":
            print("SEARCH EMPLOYEE BY NAME USING LIKE")
            name=input("Enter employee name to search:")
            e.search(name)
        case "5":
            print("UPDATE EMPLOYEE SALARY")
            id=int(input("Enter Employee ID: "))
            salary=float(input("Enter New Salary: "))
            data=(salary,id)
            e.update_salary(data)
        case "6":
            print("UPDATE EMPLOYEE DEPARTMENT")
            id=int(input("Enter Employee ID: "))
            new=int(input("Enter New Department ID:"))
            data=(new,id)
            e.update_emp(data)
        case "7":
            print("DELETE EMPLOYEE")
            id=int(input("Enter Employee ID: "))
            e.del_emp(id)
        case "8":
            print("DEPARTMENT-WISE EMPLOYEE COUNT")
            e.count_emp()
        case "9":
            print(" DEPARTMENT-WISE AVERAGE SALARY")
            e.avg_salary()
        case "10":
            print("EMPLOYEES EARNING MORE THAN OVERALL AVERAGE SALARY")
            e.overall()
        case "11":
            print("EMPLOYEES EARNING MORE THAN THEIR DEPARTMENT AVERAGE")
            e.dept_avg()
        case "12":
            print("EMPLOYEES WORKING IN IT DEPARTMENT")
            e.it_dept()
        case "13":
            print("DEPARTMENTS HAVING MORE THAN ONE EMPLOYEE")
            e.having()
        case "14":
            print("EMPLOYEE AND MANAGER NAMES USING SELF JOIN")
            e.Emp_mag()
        case "15":
            print(" DEPARTMENTS WITH NO EMPLOYEES")
            e.dept_zero()
        case "16":
            print("Test Foreign Key Constraint")
            id=int(input("Enter Employee ID: "))
            name=input("Enter Employee Name: ")
            salary=float(input("Enter Salary: "))
            title=input("Enter Job Title: ")
            d_id= int(input("Enter Department ID: "))     
            m_id=input("Enter Manager ID: ")
            if m_id=="":
                m_id=None
            else:
                m_id=int(m_id)
            data=(id,name,salary,title,d_id,m_id)
            e.test(data)
        case "17":
            print("exiting...")
            break
        case _:
            print("invalid choice ")