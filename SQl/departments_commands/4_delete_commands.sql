-- ====================================================================
-- The DELETE Statement - Departments Table
-- ====================================================================

-- --------------------------------------------------------------------
-- Basic DELETE Statement
-- --------------------------------------------------------------------
-- Deletes a specific department from the departments table.
-- Note: This might fail if there are employees associated with this department
-- due to foreign key constraints. You would need to delete or reassign
-- those employees first.
DELETE FROM departments
WHERE department_id = 6;

-- --------------------------------------------------------------------
-- WARNING: Deleting All Records
-- --------------------------------------------------------------------
-- If you omit the WHERE clause, all records in the table will be deleted!
-- For example, the following query would delete all departments from the
-- departments table.
-- DELETE FROM departments;
