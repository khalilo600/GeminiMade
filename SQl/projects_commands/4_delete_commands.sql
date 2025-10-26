-- ====================================================================
-- The DELETE Statement - Projects Table
-- ====================================================================

-- --------------------------------------------------------------------
-- Basic DELETE Statement
-- --------------------------------------------------------------------
-- Deletes a specific project from the projects table.
-- Note: This might fail if there are entries in the employee_projects
-- table referencing this project due to foreign key constraints.
-- You would need to delete those entries first.
DELETE FROM projects
WHERE project_id = 6;

-- --------------------------------------------------------------------
-- WARNING: Deleting All Records
-- --------------------------------------------------------------------
-- If you omit the WHERE clause, all records in the table will be deleted!
-- For example, the following query would delete all projects from the
-- projects table.
-- DELETE FROM projects;
