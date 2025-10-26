-- ====================================================================
-- Transactions - Projects Table
-- ====================================================================

-- This file demonstrates the use of transactions (COMMIT, ROLLBACK,
-- SAVEPOINT) in the context of the projects table.

-- --------------------------------------------------------------------
-- COMMIT Example
-- --------------------------------------------------------------------
-- This transaction inserts a new project and then commits the change,
-- making it permanent in the database.

START TRANSACTION;

-- Insert a new project
INSERT INTO projects (project_id, project_name, start_date, end_date)
VALUES (7, 'Project G', '2024-04-01', '2024-10-31');

-- Commit the changes
COMMIT;

-- --------------------------------------------------------------------
-- ROLLBACK Example
-- --------------------------------------------------------------------
-- This transaction attempts to insert a new project, but then rolls
-- back the change, effectively undoing the insert.

START TRANSACTION;

-- Insert a new project
INSERT INTO projects (project_id, project_name, start_date, end_date)
VALUES (8, 'Temporary Project', '2024-05-01', NULL);

-- Oops, decided not to keep this project. Rollback the change.
ROLLBACK;

-- --------------------------------------------------------------------
-- SAVEPOINT Example
-- --------------------------------------------------------------------
-- This transaction demonstrates using a SAVEPOINT to partially roll back
-- changes within a transaction.

START TRANSACTION;

-- Insert a first project
INSERT INTO projects (project_id, project_name, start_date, end_date)
VALUES (9, 'Initiation Phase', '2024-06-01', '2024-07-31');

-- Set a savepoint
SAVEPOINT before_second_insert;

-- Insert a second project
INSERT INTO projects (project_id, project_name, start_date, end_date)
VALUES (10, 'Planning Phase', '2024-08-01', '2024-09-30');

-- Decide to undo only the second insert, rolling back to the savepoint
ROLLBACK TO before_second_insert;

-- Commit the transaction (only 'Initiation Phase' project will be saved)
COMMIT;
