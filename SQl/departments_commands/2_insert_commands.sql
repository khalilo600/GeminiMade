-- ====================================================================
-- The INSERT INTO Statement - Departments Table
-- ====================================================================

-- --------------------------------------------------------------------
-- Basic INSERT INTO Statement
-- --------------------------------------------------------------------
-- Inserts a new department into the departments table.
INSERT INTO departments (department_id, department_name)
VALUES (4, 'Research & Development');

-- --------------------------------------------------------------------
-- Inserting Multiple Rows
-- --------------------------------------------------------------------
-- Inserts multiple new departments at once.
INSERT INTO departments (department_id, department_name) VALUES
(5, 'Customer Support'),
(6, 'Sales');
