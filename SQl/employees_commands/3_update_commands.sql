-- ====================================================================
-- The UPDATE Statement
-- ====================================================================

-- The UPDATE statement is used to modify the existing records in a table.

-- --------------------------------------------------------------------
-- Basic UPDATE Statement
-- --------------------------------------------------------------------
-- Updates the job title for a specific employee.
UPDATE employees
SET job_title = 'Senior Software Engineer'
WHERE employee_id = 2;

-- --------------------------------------------------------------------
-- Updating Multiple Columns
-- --------------------------------------------------------------------
-- You can also update multiple columns at once.
UPDATE employees
SET job_title = 'Chief Storyteller', email = 'wendy.darling@neverland.com'
WHERE employee_id = 7;

-- --------------------------------------------------------------------
-- WARNING: Updating All Records
-- --------------------------------------------------------------------
-- If you omit the WHERE clause, all records in the table will be updated!
-- For example, the following query would set the job_title of all
-- employees to 'Unemployed'.
-- UPDATE employees SET job_title = 'Unemployed';
