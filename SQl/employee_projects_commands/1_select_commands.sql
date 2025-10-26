-- ====================================================================
-- The SELECT Statement - Employee Projects Table
-- ====================================================================

-- --------------------------------------------------------------------
-- Basic SELECT Statement
-- --------------------------------------------------------------------
-- Selects all columns (*) from the employee_projects table.
SELECT * FROM employee_projects;

-- Selects specific columns from the employee_projects table.
SELECT employee_id, project_id FROM employee_projects;

-- --------------------------------------------------------------------
-- WHERE Clause
-- --------------------------------------------------------------------
-- Selects entries where a specific employee is assigned to a project.
SELECT * FROM employee_projects WHERE employee_id = 2;

-- Selects entries where a specific project has employees assigned.
SELECT * FROM employee_projects WHERE project_id = 1;

-- --------------------------------------------------------------------
-- ORDER BY Clause
-- --------------------------------------------------------------------
-- Selects all employee-project assignments and orders them by employee ID.
SELECT * FROM employee_projects ORDER BY employee_id ASC;

-- Selects all employee-project assignments and orders them by project ID.
SELECT * FROM employee_projects ORDER BY project_id DESC;

-- --------------------------------------------------------------------
-- LIMIT Clause
-- --------------------------------------------------------------------
-- Selects the first 5 employee-project assignments.
SELECT * FROM employee_projects LIMIT 5;

-- --------------------------------------------------------------------
-- GROUP BY Clause
-- --------------------------------------------------------------------
-- Counts the number of projects each employee is assigned to.
SELECT 
    employee_id, 
    COUNT(project_id) AS num_projects_assigned 
FROM 
    employee_projects 
GROUP BY 
    employee_id;

-- Counts the number of employees assigned to each project.
SELECT 
    project_id, 
    COUNT(employee_id) AS num_employees_on_project 
FROM 
    employee_projects 
GROUP BY 
    project_id;

-- --------------------------------------------------------------------
-- HAVING Clause
-- --------------------------------------------------------------------
-- Counts the number of projects each employee is assigned to and shows only
-- those employees assigned to more than 1 project.
SELECT 
    employee_id, 
    COUNT(project_id) AS num_projects_assigned 
FROM 
    employee_projects 
GROUP BY 
    employee_id
HAVING 
    COUNT(project_id) > 1;

-- --------------------------------------------------------------------
-- JOIN Clauses
-- --------------------------------------------------------------------

-- INNER JOIN: Get employee names and the projects they are working on.
SELECT 
    e.first_name, 
    e.last_name, 
    p.project_name
FROM 
    employee_projects ep
INNER JOIN 
    employees e ON ep.employee_id = e.employee_id
INNER JOIN 
    projects p ON ep.project_id = p.project_id;

-- --------------------------------------------------------------------
-- Subqueries
-- --------------------------------------------------------------------
-- Selects employees who are assigned to 'Project A'.
SELECT employee_id
FROM employee_projects
WHERE project_id = (
    SELECT project_id FROM projects WHERE project_name = 'Project A'
);
