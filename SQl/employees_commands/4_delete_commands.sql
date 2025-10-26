-- ====================================================================
-- The DELETE Statement
-- ====================================================================

-- The DELETE statement is used to delete existing records in a table.

-- --------------------------------------------------------------------
-- Basic DELETE Statement
-- --------------------------------------------------------------------
-- Deletes a specific employee from the employees table.
DELETE FROM employees
WHERE employee_id = 8;

-- --------------------------------------------------------------------
-- WARNING: Deleting All Records
-- --------------------------------------------------------------------
-- If you omit the WHERE clause, all records in the table will be deleted!
-- For example, the following query would delete all employees from the
-- employees table.
-- DELETE FROM employees;
