-- ====================================================================
-- Transactions - Employee Projects Table
-- ====================================================================

-- This file demonstrates the use of transactions (COMMIT, ROLLBACK,
-- SAVEPOINT) in the context of the employee_projects linking table.

-- --------------------------------------------------------------------
-- COMMIT Example
-- --------------------------------------------------------------------
-- This transaction assigns an employee to a project and then commits
-- the change, making it permanent in the database.

START TRANSACTION;

-- Assign employee 4 to project 1
INSERT INTO employee_projects (employee_id, project_id)
VALUES (4, 1);

-- Commit the changes
COMMIT;

-- --------------------------------------------------------------------
-- ROLLBACK Example
-- --------------------------------------------------------------------
-- This transaction attempts to assign an employee to a project, but
-- then rolls back the change, effectively undoing the assignment.

START TRANSACTION;

-- Assign employee 5 to project 2
INSERT INTO employee_projects (employee_id, project_id)
VALUES (5, 2);

-- Oops, decided not to make this assignment. Rollback the change.
ROLLBACK;

-- --------------------------------------------------------------------
-- SAVEPOINT Example
-- --------------------------------------------------------------------
-- This transaction demonstrates using a SAVEPOINT to partially roll back
-- changes within a transaction for employee-project assignments.

START TRANSACTION;

-- Assign employee 1 to project 3
INSERT INTO employee_projects (employee_id, project_id)
VALUES (1, 3);

-- Set a savepoint
SAVEPOINT before_second_assignment;

-- Assign employee 2 to project 3
INSERT INTO employee_projects (employee_id, project_id)
VALUES (2, 3);

-- Decide to undo only the second assignment, rolling back to the savepoint
ROLLBACK TO before_second_assignment;

-- Commit the transaction (only employee 1 assigned to project 3 will be saved)
COMMIT;
