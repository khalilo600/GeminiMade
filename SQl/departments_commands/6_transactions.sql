-- ====================================================================
-- Transactions - Departments Table
-- ====================================================================

-- This file demonstrates the use of transactions (COMMIT, ROLLBACK,
-- SAVEPOINT) in the context of the departments table.

-- --------------------------------------------------------------------
-- COMMIT Example
-- --------------------------------------------------------------------
-- This transaction inserts a new department and then commits the change,
-- making it permanent in the database.

START TRANSACTION;

-- Insert a new department
INSERT INTO departments (department_id, department_name)
VALUES (7, 'Operations');

-- Commit the changes
COMMIT;

-- --------------------------------------------------------------------
-- ROLLBACK Example
-- --------------------------------------------------------------------
-- This transaction attempts to insert a new department, but then rolls
-- back the change, effectively undoing the insert.

START TRANSACTION;

-- Insert a new department
INSERT INTO departments (department_id, department_name)
VALUES (8, 'Temporary Department');

-- Oops, decided not to keep this department. Rollback the change.
ROLLBACK;

-- --------------------------------------------------------------------
-- SAVEPOINT Example
-- --------------------------------------------------------------------
-- This transaction demonstrates using a SAVEPOINT to partially roll back
-- changes within a transaction.

START TRANSACTION;

-- Insert a first department
INSERT INTO departments (department_id, department_name)
VALUES (9, 'Planning');

-- Set a savepoint
SAVEPOINT before_second_insert;

-- Insert a second department
INSERT INTO departments (department_id, department_name)
VALUES (10, 'Logistics');

-- Decide to undo only the second insert, rolling back to the savepoint
ROLLBACK TO before_second_insert;

-- Commit the transaction (only 'Planning' department will be saved)
COMMIT;
