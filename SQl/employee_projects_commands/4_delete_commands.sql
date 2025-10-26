-- ====================================================================
-- The DELETE Statement - Employee Projects Table
-- ====================================================================

-- The DELETE statement is used to delete existing records in a table.

-- --------------------------------------------------------------------
-- Basic DELETE Statement
-- --------------------------------------------------------------------
-- Deletes a specific employee's assignment to a project.
DELETE FROM employee_projects
WHERE employee_id = 1 AND project_id = 2;

-- --------------------------------------------------------------------
-- Deleting all assignments for a specific employee
-- --------------------------------------------------------------------
DELETE FROM employee_projects
WHERE employee_id = 3;

-- --------------------------------------------------------------------
-- Deleting all assignments for a specific project
-- --------------------------------------------------------------------
DELETE FROM employee_projects
WHERE project_id = 1;

-- --------------------------------------------------------------------
-- WARNING: Deleting All Records
-- --------------------------------------------------------------------
-- If you omit the WHERE clause, all records in the table will be deleted!
-- For example, the following query would delete all employee-project
-- assignments.
-- DELETE FROM employee_projects;
