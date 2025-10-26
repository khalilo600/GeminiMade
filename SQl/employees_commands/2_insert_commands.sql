-- ====================================================================
-- The INSERT INTO Statement
-- ====================================================================

-- The INSERT INTO statement is used to insert new records in a table.

-- --------------------------------------------------------------------
-- Basic INSERT INTO Statement
-- --------------------------------------------------------------------
-- Inserts a new row into the employees table.
INSERT INTO employees (employee_id, first_name, last_name, email, hire_date, job_title, department_id)
VALUES (6, 'Peter', 'Pan', 'peter.pan@example.com', '2024-01-01', 'Tinkerbell Specialist', 3);

-- --------------------------------------------------------------------
-- Inserting Multiple Rows
-- --------------------------------------------------------------------
-- You can also insert multiple rows at once.
INSERT INTO employees (employee_id, first_name, last_name, email, hire_date, job_title, department_id) VALUES
(7, 'Wendy', 'Darling', 'wendy.darling@example.com', '2024-01-01', 'Storyteller', 3),
(8, 'Captain', 'Hook', 'captain.hook@example.com', '2024-01-01', 'Pirate', NULL);
