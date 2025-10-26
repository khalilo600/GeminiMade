-- Queries for the employees table

-- 1. Find the 10 most recently hired employees
SELECT * 
FROM employees 
ORDER BY hire_date DESC 
LIMIT 10;

-- 2. Count the number of employees in each department
SELECT 
    department_id, 
    COUNT(*) AS num_employees 
FROM 
    employees 
GROUP BY 
    department_id 
ORDER BY 
    num_employees DESC;
