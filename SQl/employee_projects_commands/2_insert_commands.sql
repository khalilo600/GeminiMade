-- ====================================================================
-- The INSERT INTO Statement - Employee Projects Table
-- ====================================================================

-- --------------------------------------------------------------------
-- Basic INSERT INTO Statement
-- --------------------------------------------------------------------
-- Assigns an employee to a project.
INSERT INTO employee_projects (employee_id, project_id)
VALUES (1, 2);

-- --------------------------------------------------------------------
-- Inserting Multiple Rows
-- --------------------------------------------------------------------
-- Assigns multiple employees to projects.
INSERT INTO employee_projects (employee_id, project_id) VALUES
(3, 1),
(5, 3);
