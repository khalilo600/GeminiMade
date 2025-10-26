-- ====================================================================
-- Functions - Employee Projects Table
-- ====================================================================

-- This file contains examples of how built-in functions can be used
-- in queries involving the employee_projects linking table.

-- --------------------------------------------------------------------
-- Numeric Functions
-- --------------------------------------------------------------------

-- COUNT: Counts the total number of employee-project assignments.
SELECT COUNT(*) AS total_assignments FROM employee_projects;

-- COUNT: Counts the number of projects each employee is assigned to.
SELECT employee_id, COUNT(project_id) AS projects_per_employee FROM employee_projects GROUP BY employee_id;

-- COUNT: Counts the number of employees assigned to each project.
SELECT project_id, COUNT(employee_id) AS employees_per_project FROM employee_projects GROUP BY project_id;

-- --------------------------------------------------------------------
-- String Functions (used with JOINs to get names)
-- --------------------------------------------------------------------

-- CONCAT: Concatenates employee and project names for assignments.
SELECT 
    CONCAT(e.first_name, ' ', e.last_name) AS employee_name,
    p.project_name
FROM 
    employee_projects ep
JOIN 
    employees e ON ep.employee_id = e.employee_id
JOIN 
    projects p ON ep.project_id = p.project_id;
