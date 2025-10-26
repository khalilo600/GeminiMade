-- ====================================================================
-- The SELECT Statement - Projects Table
-- ====================================================================

-- --------------------------------------------------------------------
-- Basic SELECT Statement
-- --------------------------------------------------------------------
-- Selects all columns (*) from the projects table.
SELECT * FROM projects;

-- Selects specific columns from the projects table.
SELECT project_id, project_name, start_date FROM projects;

-- --------------------------------------------------------------------
-- WHERE Clause
-- --------------------------------------------------------------------
-- Selects projects that started after a specific date.
SELECT * FROM projects WHERE start_date > '2023-01-01';

-- Selects projects that are still ongoing (end_date is in the future or NULL).
SELECT * FROM projects WHERE end_date IS NULL OR end_date > CURDATE();

-- --------------------------------------------------------------------
-- ORDER BY Clause
-- --------------------------------------------------------------------
-- Selects all projects and orders them by project name in ascending order.
SELECT * FROM projects ORDER BY project_name ASC;

-- Selects all projects and orders them by start date in descending order.
SELECT * FROM projects ORDER BY start_date DESC;

-- --------------------------------------------------------------------
-- LIMIT Clause
-- --------------------------------------------------------------------
-- Selects the first 3 projects.
SELECT * FROM projects LIMIT 3;

-- --------------------------------------------------------------------
-- GROUP BY Clause
-- --------------------------------------------------------------------
-- Counts the number of employees assigned to each project.
-- This requires joining with the employee_projects table.
SELECT 
    p.project_name, 
    COUNT(ep.employee_id) AS num_assigned_employees 
FROM 
    projects p
LEFT JOIN 
    employee_projects ep ON p.project_id = ep.project_id
GROUP BY 
    p.project_name;

-- --------------------------------------------------------------------
-- HAVING Clause
-- --------------------------------------------------------------------
-- Counts the number of employees assigned to each project and shows only
-- those projects with more than 1 assigned employee.
SELECT 
    p.project_name, 
    COUNT(ep.employee_id) AS num_assigned_employees 
FROM 
    projects p
LEFT JOIN 
    employee_projects ep ON p.project_id = ep.project_id
GROUP BY 
    p.project_name
HAVING 
    COUNT(ep.employee_id) > 1;

-- --------------------------------------------------------------------
-- JOIN Clauses
-- --------------------------------------------------------------------

-- INNER JOIN: Returns projects that have assigned employees.
SELECT 
    p.project_name, 
    e.first_name, 
    e.last_name
FROM 
    projects p
INNER JOIN 
    employee_projects ep ON p.project_id = ep.project_id
INNER JOIN 
    employees e ON ep.employee_id = e.employee_id;

-- LEFT JOIN: Returns all projects, and any matching assigned employees.
SELECT 
    p.project_name, 
    e.first_name, 
    e.last_name
FROM 
    projects p
LEFT JOIN 
    employee_projects ep ON p.project_id = ep.project_id
LEFT JOIN 
    employees e ON ep.employee_id = e.employee_id;

-- --------------------------------------------------------------------
-- UNION Clause
-- --------------------------------------------------------------------
-- Combines project names and department names.
SELECT project_name FROM projects
UNION
SELECT department_name FROM departments;

-- --------------------------------------------------------------------
-- CASE Statement
-- --------------------------------------------------------------------
-- Categorizes projects based on their end date.
SELECT 
    project_name,
    start_date,
    end_date,
    CASE
        WHEN end_date IS NULL THEN 'Ongoing'
        WHEN end_date < CURDATE() THEN 'Completed'
        ELSE 'Upcoming'
    END AS project_status
FROM 
    projects;

-- --------------------------------------------------------------------
-- Subqueries
-- --------------------------------------------------------------------
-- Selects projects that have at least one employee from the 'Engineering' department.
SELECT project_name
FROM projects
WHERE project_id IN (
    SELECT ep.project_id
    FROM employee_projects ep
    JOIN employees e ON ep.employee_id = e.employee_id
    JOIN departments d ON e.department_id = d.department_id
    WHERE d.department_name = 'Engineering'
);
