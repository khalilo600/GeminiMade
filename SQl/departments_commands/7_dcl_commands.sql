-- ====================================================================
-- Data Control Language (DCL) - Departments Table
-- ====================================================================

-- DCL commands are used to control access to data in the database.

-- --------------------------------------------------------------------
-- GRANT
-- --------------------------------------------------------------------
-- The GRANT command is used to give user's access privileges to the database.

-- Grant SELECT access on the departments table to a user named 'dept_viewer'
-- Note: You will need to have a user named 'dept_viewer' created in your database.
-- CREATE USER 'dept_viewer'@'localhost' IDENTIFIED BY 'password';
GRANT SELECT ON departments TO 'dept_viewer'@'localhost';

-- Grant INSERT and UPDATE privileges on the departments table to a user named 'dept_manager'
-- CREATE USER 'dept_manager'@'localhost' IDENTIFIED BY 'password';
GRANT INSERT, UPDATE ON departments TO 'dept_manager'@'localhost';

-- --------------------------------------------------------------------
-- REVOKE
-- --------------------------------------------------------------------
-- The REVOKE command is used to take back permissions from a user.

-- Revoke SELECT access on the departments table from the user 'dept_viewer'
REVOKE SELECT ON departments FROM 'dept_viewer'@'localhost';

-- Revoke INSERT privileges on the departments table from the user 'dept_manager'
REVOKE INSERT ON departments FROM 'dept_manager'@'localhost';
