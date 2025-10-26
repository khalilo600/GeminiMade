-- ====================================================================
-- Data Control Language (DCL) - Projects Table
-- ====================================================================

-- DCL commands are used to control access to data in the database.

-- --------------------------------------------------------------------
-- GRANT
-- --------------------------------------------------------------------
-- The GRANT command is used to give user's access privileges to the database.

-- Grant SELECT access on the projects table to a user named 'project_viewer'
-- Note: You will need to have a user named 'project_viewer' created in your database.
-- CREATE USER 'project_viewer'@'localhost' IDENTIFIED BY 'password';
GRANT SELECT ON projects TO 'project_viewer'@'localhost';

-- Grant INSERT and UPDATE privileges on the projects table to a user named 'project_manager'
-- CREATE USER 'project_manager'@'localhost' IDENTIFIED BY 'password';
GRANT INSERT, UPDATE ON projects TO 'project_manager'@'localhost';

-- --------------------------------------------------------------------
-- REVOKE
-- --------------------------------------------------------------------
-- The REVOKE command is used to take back permissions from a user.

-- Revoke SELECT access on the projects table from the user 'project_viewer'
REVOKE SELECT ON projects FROM 'project_viewer'@'localhost';

-- Revoke INSERT privileges on the projects table from the user 'project_manager'
REVOKE INSERT ON projects FROM 'project_manager'@'localhost';
