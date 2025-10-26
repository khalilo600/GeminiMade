-- ====================================================================
-- The UPDATE Statement - Employee Projects Table
-- ====================================================================

-- The UPDATE statement is used to modify existing records in a table.
-- For linking tables like employee_projects, updates are less common
-- as changing an employee_id or project_id effectively means reassigning
-- an employee to a different project or vice-versa. This is often handled
-- by deleting the old entry and inserting a new one.

-- --------------------------------------------------------------------
-- Example UPDATE Statement (Use with caution)
-- --------------------------------------------------------------------
-- Reassigns employee_id 1 from project_id 1 to project_id 2.
-- Note: This assumes the combination (1, 2) does not already exist.
-- If it does, you might get a primary key violation.
UPDATE employee_projects
SET project_id = 2
WHERE employee_id = 1 AND project_id = 1;
