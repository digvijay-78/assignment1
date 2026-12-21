--Q66.
-- Display employees whose salary is less than their department
-- average salary but greater than the company's overall average
-- salary.
select ename from employee_4nov as e where salary < (select avg(salary) from employee_4nov where e.dept_id= dept_id ) 
and salary >(select avg (salary) from employee_4nov);


-- Q67.
-- Display the highest-paid employee from each department without
-- using GROUP BY to directly select the employee.
select ename from employee_4nov where (dept_id,salary) in (select dept_id,max(salary) from employee_4nov group by dept_id);

--Q68.Display the second-highest salary employee from each department.

select ename from employee_4nov as e1 where (dept_id,salary) in (select dept_id,max(salary) from employee_4nov as e2 where salary <(select max(salary) from employee_4nov as e3 where e3.dept_id=e2.dept_id) group by dept_id) ;

--Q69.Display departments that have at least two employees.

select dept_id from employee_4nov group by dept_id having count(*)>=2;

-- Q70.Display employees working in departments that have more employees
-- than the HR department.

select ename from employee_4nov where dept_id in (select dept_id from employee_4nov group by dept_id having count(*)> (select count(*) FROM employee_4nov where dept_id=1));

-- Q71.Display employees working in departments that have fewer employees
-- than the IT department.
