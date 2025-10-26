-- ====================================================================
-- Functions - Departments Table
-- ====================================================================

-- This file contains examples of various built-in functions applied to
-- the departments table.

-- --------------------------------------------------------------------
-- String Functions
-- --------------------------------------------------------------------

-- CONCAT: Concatenates a string with the department name.
SELECT CONCAT('Department: ', department_name) AS full_department_info FROM departments;

-- UPPER: Converts the department name to uppercase.
SELECT UPPER(department_name) AS upper_department_name FROM departments;

-- LOWER: Converts the department name to lowercase.
SELECT LOWER(department_name) AS lower_department_name FROM departments;

-- LENGTH: Returns the length of the department name.
SELECT department_name, LENGTH(department_name) AS name_length FROM departments;

-- SUBSTRING: Extracts a substring from the department name.
SELECT department_name, SUBSTRING(department_name, 1, 3) AS name_prefix FROM departments;

-- --------------------------------------------------------------------
-- Numeric Functions
-- --------------------------------------------------------------------

-- COUNT: Returns the number of departments.
SELECT COUNT(*) AS total_departments FROM departments;

-- --------------------------------------------------------------------
-- Date Functions (Not directly applicable to departments table, but shown for completeness)
-- --------------------------------------------------------------------

-- Example of using a date function (e.g., NOW()) in a department context
SELECT department_name, NOW() AS current_timestamp FROM departments;
