-- *Q1.*The HR department wants to display all employees with their respective department names.
-- Write a query using INNER JOIN.

select * from employee as e inner join department as d on e.dept_id=d.dept_id;

-- *Q2.*The IT department wants to see its employees.
-- Display employee ID, employee name, salary, and department name for employees working in IT.
select emp_id,emp_name,salary,dept_name from employee as e inner join department as d on e.dept_id=d.dept_id where dept_name="it";

-- *Q3.*The company wants to find employees earning more than 50000.
-- Display employee name, salary, and department name.
select emp_name,salary,dept_name from employee as e inner join department as d on e.dept_id=d.dept_id where salary>50000;

--*Q4.*The management wants to display all projects along with their department names and budgets.
select * from project as p inner join department as d on p.dept_id=d.dept_id;

-- *Q5.*
-- Display employees who work in the Finance or Sales department.

select * from employee as e inner join department as d on e.dept_id=d.dept_id where dept_name in ("Finance","Sales");


--*Q6.*

-- The HR department wants a complete employee list, including employees who are not assigned to any department.

-- Write a query using LEFT JOIN.
 select * from department as d left join employee as e on e.dept_id=d.dept_id;

-- *Q7.*

-- Find employees who do not belong to any department.

select * from employee as e left join department as d on e.dept_id=d.dept_id where dept_name is null;


-- *Q8.*

-- The management wants to see all departments with their employees, including departments that have no employees.

 select * from employee as e right join department as d on d.dept_id=e.dept_id;


-- *Q9.*

-- Find the departments that currently have no employees.
 select * from department as d left join employee as e on e.dept_id=d.dept_id where e.dept_id is null;


-- *Q10.*

-- The company wants to display all departments and their projects, including departments that have no projects.

-- Use RIGHT JOIN.

 select * from project as p right join department as d on d.dept_id=p.dept_id;


-- *Q11.*

-- The management wants a complete report of all employees and departments.

-- Display all employees and all departments, including unmatched records.

-- Use LEFT JOIN, RIGHT JOIN, and UNION.

select * from employee as e left join department as d on d.dept_id=e.dept_id union select * from employee as e right join department as d on d.dept_id=e.dept_id;

-- *Q12.*
-- Find employees without departments and departments without employees in a single result.
-- Use FULL OUTER JOIN simulation.

select * from employee as e left join department as d on d.dept_id=e.dept_id where d.dept_id is null 
union 
select * from employee as e right join department as d on e.dept_id=d.dept_id where e.dept_id is null;

-- *Q13.*
-- The company wants to display each employee's name along with their manager's name.
-- Use SELF JOIN.
select e.emp_name AS employee_name,e2.emp_name AS manager_name 
from employee as e join employee as e2 on e2.emp_id=e.manager_id; 


-- *Q14.*
-- Find employees who do not have any manager.
select emp_name 
from employee where manager_id is null; 

select e.emp_name AS employee_name ,e2.emp_name as manager_name
 from employee as e left join employee as e2 on e2.emp_id=e.manager_id where e.manager_id is null;

-- *Q15.*
-- The management wants to find employees whose salary is greater than their manager's salary.
-- Display employee name, employee salary, manager name, and manager salary.

SELECT E.EMP_NAME AS EMPLOYEE,E.SALARY AS SALARY,M.EMP_NAME AS MANAGER,M.SALARY AS MANAGER_SALARY FROM EMPLOYEE AS E
 JOIN
EMPLOYEE M ON E.MANAGER_ID=M.EMP_ID WHERE E.SALARY>M.SALARY;

-- *Q16.*

-- Find employees who report to the same manager.

-- Display both employee names and their manager's name.

select e1.emp_name AS employee_name1,e2.emp_name as employee_name2, m.emp_name as manager_name from employee as e1
 join  employee as e2 on e1.manager_id=e2.manager_id join employee as m on e1.manager_id=m.emp_id where e1.emp_id>e2.emp_id;


-- *Q17.*
-- The project manager wants a report containing employee names, project names, and working hours.
-- Use the employee, employee_project, and project tables

select e.emp_name ,p.project_name,ep.hours_worked from employee as e join employee_project as ep on ep.emp_id=e.emp_id
join project as p on ep.project_id=p.project_id;

-- *Q18.*
-- Display project names along with their department names and budgets.
select p.project_name,d.dept_name,p.budget from project as p join department as d on d.dept_id=p.dept_id;

-- *Q19.*
-- The company wants a complete employee project report.
-- Display employee name, department name, project name, and working hours.

select e.emp_name,d.dept_name,p.project_name,ep.hours_worked from employee as e join department as d on d.dept_id=e.dept_id
join employee_project AS ep on e.emp_id = ep.emp_id join project as p on ep.project_id=p.project_id;


-- *Q20.*
-- Find employees working on projects having a budget greater than 300000.
-- Display employee name, project name, and project budget.

select e.emp_name ,p.project_name,p.budget from employee as e join employee_project as ep on e.emp_id=ep.emp_id join project as p on p.project_id=ep.project_id where p.budget>300000; 


-- *Q21.*
-- Find the total number of employees in each department, including departments having zero employees.

select d.dept_name,count(e.emp_id) from department as d left join employee AS e on d.dept_id = e.dept_id group by d.dept_id,d.dept_name;

-- *Q22.*
-- Find the average salary of employees in each department.
-- Display department name and average salary.

select d.dept_name,avg(salary) from department as d join employee AS e on d.dept_id=e.dept_id group by d.dept_id,d.dept_name;


--*Q23.*Find the total number of employees working on each project, including projects having zero employees.

select p.project_name,count(ep.emp_id) as t from project as p left join employee_project as ep on p.project_id = ep.project_id group by  p.project_name,p.project_id;


-- *Q24.*The management wants to know the total working hours of each project.
-- Display project name and total working hours.

select p.project_name ,sum(ep.hours_worked) from project as p join employee_project as ep on p.project_id=ep.project_id group by project_name,project_id;


-- *Q25.*
-- Find departments having more than two employees.
-- Display department name and employee count.

select d.dept_name,count(e.emp_id) as t from department as d join employee AS e on e.dept_id=d.dept_id group by d.dept_id,d.dept_name having t>2;


-- *Q26.*Find employees who are working on more than one project.
-- Display employee name and total project count.

select e.emp_name,count(ep.project_id) as project_count from employee as e inner 
join employee_project as ep on e.emp_id=ep.emp_id group by e.emp_id,e.emp_name having count(ep.project_id)>1;


-- *Q27.*

-- Find employees who are not assigned to any project but belong to a department.

 select e.emp_name,count(ep.project_id) as project_count from employee as e left join employee_project as ep on e.emp_id=ep.emp_id where e.dept_id is not null group by e.emp_id,e.emp_name having project_count=0 ;