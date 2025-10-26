-- ====================================================================
-- The SELECT Statement - A Comprehensive Guide
-- ====================================================================

-- The SELECT statement is used to query the database and retrieve data
-- that matches criteria that you specify.

-- --------------------------------------------------------------------
-- Basic SELECT Statement
-- --------------------------------------------------------------------
-- Selects all columns (*) from the employees table.
SELECT * FROM employees;

-- Selects specific columns from the employees table.
SELECT first_name, last_name, email FROM employees;

-- --------------------------------------------------------------------
-- WHERE Clause
-- --------------------------------------------------------------------
-- The WHERE clause is used to filter records. It is used to extract
-- only those records that fulfill a specified condition.

-- Selects employees with the job title 'Software Engineer'.
SELECT * FROM employees WHERE job_title = 'Software Engineer';

-- Selects employees hired after a specific date.
SELECT * FROM employees WHERE hire_date > '2023-01-01';

-- --------------------------------------------------------------------
-- ORDER BY Clause
-- --------------------------------------------------------------------
-- The ORDER BY clause is used to sort the result-set in ascending or
-- descending order.

-- Selects all employees and orders them by last name in ascending order.
SELECT * FROM employees ORDER BY last_name ASC;

-- Selects all employees and orders them by hire date in descending order.
SELECT * FROM employees ORDER BY hire_date DESC;

-- --------------------------------------------------------------------
-- LIMIT Clause
-- --------------------------------------------------------------------
-- The LIMIT clause is used to specify the number of records to return.

-- Selects the first 5 employees.
SELECT * FROM employees LIMIT 5;

-- --------------------------------------------------------------------
-- GROUP BY Clause
-- --------------------------------------------------------------------
-- The GROUP BY statement groups rows that have the same values into
-- summary rows, like "find the number of employees in each department".
-- The GROUP BY statement is often used with aggregate functions (COUNT,
-- MAX, MIN, SUM, AVG) to group the result-set by one or more columns.

-- Counts the number of employees in each department.
SELECT 
    department_id, 
    COUNT(*) AS num_employees 
FROM 
    employees 
GROUP BY 
    department_id;

-- --------------------------------------------------------------------
-- HAVING Clause
-- --------------------------------------------------------------------
-- The HAVING clause was added to SQL because the WHERE keyword could not
-- be used with aggregate functions. The HAVING clause is used to filter
-- groups based on a condition.

-- Counts the number of employees in each department and shows only
-- those departments with more than 1 employee.
SELECT 
    department_id, 
    COUNT(*) AS num_employees 
FROM 
    employees 
GROUP BY 
    department_id
HAVING 
    COUNT(*) > 1;

-- --------------------------------------------------------------------
-- JOIN Clauses
-- --------------------------------------------------------------------

-- INNER JOIN: Returns records that have matching values in both tables.
SELECT 
    e.first_name, 
    e.last_name, 
    d.department_name
FROM 
    employees e
INNER JOIN 
    departments d ON e.department_id = d.department_id;

-- LEFT JOIN: Returns all records from the left table, and the matched
-- records from the right table.
SELECT 
    d.department_name, 
    COUNT(e.employee_id) AS num_employees
FROM 
    departments d
LEFT JOIN 
    employees e ON d.department_id = e.department_id
GROUP BY 
    d.department_name;

-- --------------------------------------------------------------------
-- UNION Clause
-- --------------------------------------------------------------------
-- The UNION operator is used to combine the result-set of two or more
-- SELECT statements. Each SELECT statement within UNION must have the
-- same number of columns. The columns must also have similar data types.
-- Also, the columns in each SELECT statement must be in the same order.

-- Selects all department names and project names into a single column.
SELECT department_name FROM departments
UNION
SELECT project_name FROM projects;

-- --------------------------------------------------------------------
-- CASE Statement
-- --------------------------------------------------------------------
-- The CASE statement goes through conditions and returns a value when
-- the first condition is met (like an if-then-else statement).

-- Categorizes employees based on their hire date.
SELECT 
    first_name, 
    last_name, 
    hire_date,
    CASE
        WHEN hire_date > '2023-01-01' THEN 'New Employee'
        ELSE 'Existing Employee'
    END AS employee_status
FROM 
    employees;

-- --------------------------------------------------------------------
-- Subqueries
-- --------------------------------------------------------------------
-- A subquery is a query within a query.

-- Selects all employees who work in the 'Engineering' department.
SELECT * 
FROM employees 
WHERE department_id = (SELECT department_id FROM departments WHERE department_name = 'Engineering');
