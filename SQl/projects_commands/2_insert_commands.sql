-- ====================================================================
-- The INSERT INTO Statement - Projects Table
-- ====================================================================

-- --------------------------------------------------------------------
-- Basic INSERT INTO Statement
-- --------------------------------------------------------------------
-- Inserts a new project into the projects table.
INSERT INTO projects (project_id, project_name, start_date, end_date)
VALUES (4, 'Project D', '2024-01-15', '2024-06-30');

-- --------------------------------------------------------------------
-- Inserting Multiple Rows
-- --------------------------------------------------------------------
-- Inserts multiple new projects at once.
INSERT INTO projects (project_id, project_name, start_date, end_date) VALUES
(5, 'Project E', '2024-02-01', NULL),
(6, 'Project F', '2024-03-01', '2024-09-30');
