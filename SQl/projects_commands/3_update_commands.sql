-- ====================================================================
-- The UPDATE Statement - Projects Table
-- ====================================================================

-- --------------------------------------------------------------------
-- Basic UPDATE Statement
-- --------------------------------------------------------------------
-- Updates the end date for a specific project.
UPDATE projects
SET end_date = '2024-07-31'
WHERE project_id = 4;

-- --------------------------------------------------------------------
-- Updating Multiple Columns
-- --------------------------------------------------------------------
-- Updates the project name and start date for a specific project.
UPDATE projects
SET project_name = 'New Project E', start_date = '2024-02-15'
WHERE project_id = 5;

-- --------------------------------------------------------------------
-- WARNING: Updating All Records
-- --------------------------------------------------------------------
-- If you omit the WHERE clause, all records in the table will be updated!
-- For example, the following query would set the end_date of all
-- projects to a future date.
-- UPDATE projects SET end_date = '2025-12-31';
