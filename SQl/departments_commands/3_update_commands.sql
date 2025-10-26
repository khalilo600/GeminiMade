-- ====================================================================
-- The UPDATE Statement - Departments Table
-- ====================================================================

-- --------------------------------------------------------------------
-- Basic UPDATE Statement
-- --------------------------------------------------------------------
-- Updates the name of a specific department.
UPDATE departments
SET department_name = 'R&D'
WHERE department_id = 4;

-- --------------------------------------------------------------------
-- WARNING: Updating All Records
-- --------------------------------------------------------------------
-- If you omit the WHERE clause, all records in the table will be updated!
-- For example, the following query would change the name of all
-- departments to 'Old Department Name'.
-- UPDATE departments SET department_name = 'Old Department Name';
