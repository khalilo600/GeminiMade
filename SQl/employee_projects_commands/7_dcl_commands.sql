-- ====================================================================
-- Data Control Language (DCL) - Employee Projects Table
-- ====================================================================

-- DCL commands are used to control access to data in the database.

-- --------------------------------------------------------------------
-- GRANT
-- --------------------------------------------------------------------
-- The GRANT command is used to give user's access privileges to the database.

-- Grant SELECT access on the employee_projects table to a user named 'assignment_viewer'
-- Note: You will need to have a user named 'assignment_viewer' created in your database.
-- CREATE USER 'assignment_viewer'@'localhost' IDENTIFIED BY 'password';
GRANT SELECT ON employee_projects TO 'assignment_viewer'@'localhost';

-- Grant INSERT and DELETE privileges on the employee_projects table to a user named 'assignment_manager'
-- CREATE USER 'assignment_manager'@'localhost' IDENTIFIED BY 'password';
GRANT INSERT, DELETE ON employee_projects TO 'assignment_manager'@'localhost';

-- --------------------------------------------------------------------
-- REVOKE
-- --------------------------------------------------------------------
-- The REVOKE command is used to take back permissions from a user.

-- Revoke SELECT access on the employee_projects table from the user 'assignment_viewer'
REVOKE SELECT ON employee_projects FROM 'assignment_viewer'@'localhost';

-- Revoke INSERT privileges on the employee_projects table from the user 'assignment_manager'
REVOKE INSERT ON employee_projects FROM 'assignment_manager'@'localhost';
