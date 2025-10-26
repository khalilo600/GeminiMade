-- ====================================================================
-- Transactions
-- ====================================================================

-- A transaction is a sequence of operations performed as a single
-- logical unit of work. A transaction has four key properties (ACID):
-- Atomicity, Consistency, Isolation, and Durability.

-- --------------------------------------------------------------------
-- COMMIT
-- --------------------------------------------------------------------
-- The COMMIT command is used to save all the work done in a transaction.

-- Start a new transaction
START TRANSACTION;

-- Insert a new employee
INSERT INTO employees (employee_id, first_name, last_name, email, hire_date, job_title, department_id)
VALUES (9, 'Smee', 'Pirate', 'smee.pirate@example.com', '2024-01-01', 'First Mate', NULL);

-- Update an existing employee
UPDATE employees
SET job_title = 'Captain'
WHERE employee_id = 8;

-- Commit the changes to the database
COMMIT;

-- --------------------------------------------------------------------
-- ROLLBACK
-- --------------------------------------------------------------------
-- The ROLLBACK command is used to undo the work done in the current
-- transaction.

-- Start a new transaction
START TRANSACTION;

-- Insert a new employee
INSERT INTO employees (employee_id, first_name, last_name, email, hire_date, job_title, department_id)
VALUES (10, 'Tiger', 'Lily', 'tiger.lily@example.com', '2024-01-01', 'Princess', NULL);

-- Oops, we made a mistake. Let's undo the insert.
ROLLBACK;

-- --------------------------------------------------------------------
-- SAVEPOINT
-- --------------------------------------------------------------------
-- The SAVEPOINT command is used to set a point within a transaction to
-- which you can later roll back.

-- Start a new transaction
START TRANSACTION;

-- Insert a new employee
INSERT INTO employees (employee_id, first_name, last_name, email, hire_date, job_title, department_id)
VALUES (11, 'Lost', 'Boy', 'lost.boy@example.com', '2024-01-01', 'Follower', NULL);

-- Create a savepoint
SAVEPOINT my_savepoint;

-- Insert another new employee
INSERT INTO employees (employee_id, first_name, last_name, email, hire_date, job_title, department_id)
VALUES (12, 'Michael', 'Darling', 'michael.darling@example.com', '2024-01-01', 'Brother', 3);

-- Oops, we made a mistake. Let's roll back to the savepoint.
ROLLBACK TO my_savepoint;

-- Commit the transaction (only the first insert will be saved)
COMMIT;
