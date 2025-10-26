-- Example Queries

-- 1. Get a list of all employees and their department name
SELECT 
    e.first_name, 
    e.last_name, 
    d.department_name
FROM 
    employees e
INNER JOIN 
    departments d ON e.department_id = d.department_id;

-- 2. Get a list of all employees and the projects they are working on
SELECT
    e.first_name,
    e.last_name,
    p.project_name
FROM
    employees e
JOIN
    employee_projects ep ON e.employee_id = ep.employee_id
JOIN
    projects p ON ep.project_id = p.project_id;

-- 3. Get a count of employees in each department
SELECT
    d.department_name,
    COUNT(e.employee_id) AS num_employees
FROM
    departments d
LEFT JOIN
    employees e ON d.department_id = e.department_id
GROUP BY
    d.department_name;
