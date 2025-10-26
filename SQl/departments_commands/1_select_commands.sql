-- ====================================================================
-- The SELECT Statement - Departments Table
-- ====================================================================

-- --------------------------------------------------------------------
-- Basic SELECT Statement
-- --------------------------------------------------------------------
-- Selects all columns (*) from the departments table.
SELECT * FROM departments;

-- Selects specific columns from the departments table.
SELECT department_id, department_name FROM departments;

-- --------------------------------------------------------------------
-- WHERE Clause
-- --------------------------------------------------------------------
-- Selects the department named 'Engineering'.
SELECT * FROM departments WHERE department_name = 'Engineering';

-- --------------------------------------------------------------------
-- ORDER BY Clause
-- --------------------------------------------------------------------
-- Selects all departments and orders them by department name in ascending order.
SELECT * FROM departments ORDER BY department_name ASC;

-- --------------------------------------------------------------------
-- LIMIT Clause
-- --------------------------------------------------------------------
-- Selects the first 2 departments.
SELECT * FROM departments LIMIT 2;

-- --------------------------------------------------------------------
-- GROUP BY Clause
-- --------------------------------------------------------------------
-- Counts the number of employees in each department.
-- This requires joining with the employees table.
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
-- HAVING Clause
-- --------------------------------------------------------------------
-- Counts the number of employees in each department and shows only
-- those departments with more than 1 employee.
SELECT 
    d.department_name, 
    COUNT(e.employee_id) AS num_employees 
FROM 
    departments d
LEFT JOIN 
    employees e ON d.department_id = e.department_id
GROUP BY 
    d.department_name
HAVING 
    COUNT(e.employee_id) > 1;

-- --------------------------------------------------------------------
-- JOIN Clauses
-- --------------------------------------------------------------------

-- INNER JOIN: Returns departments that have matching employees.
SELECT 
    d.department_name, 
    e.first_name, 
    e.last_name
FROM 
    departments d
INNER JOIN 
    employees e ON d.department_id = e.department_id;

-- LEFT JOIN: Returns all departments, and any matching employees.
SELECT 
    d.department_name, 
    e.first_name, 
    e.last_name
FROM 
    departments d
LEFT JOIN 
    employees e ON d.department_id = e.department_id;

-- --------------------------------------------------------------------
-- UNION Clause
-- --------------------------------------------------------------------
-- Combines department names and project names.
SELECT department_name FROM departments
UNION
SELECT project_name FROM projects;

-- --------------------------------------------------------------------
-- CASE Statement
-- --------------------------------------------------------------------
-- Categorizes departments based on their ID.
SELECT 
    department_name,
    CASE
        WHEN department_id = 1 THEN 'Core Department'
        ELSE 'Support Department'
    END AS department_type
FROM 
    departments;

-- --------------------------------------------------------------------
-- Subqueries
-- --------------------------------------------------------------------
-- Selects departments that have employees hired after a specific date.
SELECT department_name
FROM departments
WHERE department_id IN (
    SELECT department_id
    FROM employees
    WHERE hire_date > '2023-06-01'
);
