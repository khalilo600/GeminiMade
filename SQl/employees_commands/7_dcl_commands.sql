-- ====================================================================
-- Data Control Language (DCL)
-- ====================================================================

-- DCL commands are used to control access to data in the database.

-- --------------------------------------------------------------------
-- GRANT
-- --------------------------------------------------------------------
-- The GRANT command is used to give user's access privileges to the database.

-- Grant SELECT access on the employees table to a user named 'guest'
-- Note: You will need to have a user named 'guest' created in your database.
-- CREATE USER 'guest'@'localhost' IDENTIFIED BY 'password';
GRANT SELECT ON employees TO 'guest'@'localhost';

-- Grant all privileges on the employees table to a user named 'admin'
-- CREATE USER 'admin'@'localhost' IDENTIFIED BY 'password';
GRANT ALL PRIVILEGES ON employees TO 'admin'@'localhost';

-- --------------------------------------------------------------------
-- REVOKE
-- --------------------------------------------------------------------
-- The REVOKE command is used to take back permissions from a user.

-- Revoke SELECT access on the employees table from the user 'guest'
REVOKE SELECT ON employees FROM 'guest'@'localhost';

-- Revoke all privileges on the employees table from the user 'admin'
REVOKE ALL PRIVILEGES ON employees FROM 'admin'@'localhost';
