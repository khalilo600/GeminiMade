-- ====================================================================
-- Functions - Projects Table
-- ====================================================================

-- This file contains examples of various built-in functions applied to
-- the projects table.

-- --------------------------------------------------------------------
-- String Functions
-- --------------------------------------------------------------------

-- CONCAT: Concatenates a string with the project name.
SELECT CONCAT('Project: ', project_name) AS full_project_info FROM projects;

-- UPPER: Converts the project name to uppercase.
SELECT UPPER(project_name) AS upper_project_name FROM projects;

-- LOWER: Converts the project name to lowercase.
SELECT LOWER(project_name) AS lower_project_name FROM projects;

-- LENGTH: Returns the length of the project name.
SELECT project_name, LENGTH(project_name) AS name_length FROM projects;

-- SUBSTRING: Extracts a substring from the project name.
SELECT project_name, SUBSTRING(project_name, 1, 7) AS name_prefix FROM projects;

-- --------------------------------------------------------------------
-- Numeric Functions
-- --------------------------------------------------------------------

-- COUNT: Returns the number of projects.
SELECT COUNT(*) AS total_projects FROM projects;

-- --------------------------------------------------------------------
-- Date Functions
-- --------------------------------------------------------------------

-- YEAR: Returns the year part for a given start_date.
SELECT project_name, start_date, YEAR(start_date) AS start_year FROM projects;

-- MONTH: Returns the month part for a given end_date.
SELECT project_name, end_date, MONTH(end_date) AS end_month FROM projects;

-- DATEDIFF: Returns the number of days between the start and end date of a project.
SELECT project_name, start_date, end_date, DATEDIFF(end_date, start_date) AS project_duration_days FROM projects;

-- CURDATE: Shows the current date alongside project names.
SELECT project_name, CURDATE() AS current_date FROM projects;
