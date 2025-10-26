-- ====================================================================
-- Advanced Functions
-- ====================================================================

-- This file contains examples of various built-in functions for
-- manipulating strings, numbers, and dates.

-- --------------------------------------------------------------------
-- String Functions
-- --------------------------------------------------------------------

-- CONCAT: Concatenates two or more strings.
SELECT CONCAT(first_name, ' ', last_name) AS full_name FROM employees;

-- UPPER: Converts a string to uppercase.
SELECT UPPER(first_name) FROM employees;

-- LOWER: Converts a string to lowercase.
SELECT LOWER(last_name) FROM employees;

-- LENGTH: Returns the length of a string.
SELECT first_name, LENGTH(first_name) AS name_length FROM employees;

-- SUBSTRING: Extracts a substring from a string.
SELECT SUBSTRING(email, 1, 5) AS email_prefix FROM employees;

-- --------------------------------------------------------------------
-- Numeric Functions
-- --------------------------------------------------------------------

-- AVG: Returns the average value of a numeric column.
-- Note: Our current table does not have a numeric column for this example.
-- SELECT AVG(salary) FROM employees;

-- COUNT: Returns the number of rows.
SELECT COUNT(*) FROM employees;

-- MAX: Returns the largest value of the selected column.
-- SELECT MAX(salary) FROM employees;

-- MIN: Returns the smallest value of the selected column.
-- SELECT MIN(salary) FROM employees;

-- SUM: Returns the sum of a numeric column.
-- SELECT SUM(salary) FROM employees;

-- --------------------------------------------------------------------
-- Date Functions
-- --------------------------------------------------------------------

-- NOW: Returns the current date and time.
SELECT NOW();

-- CURDATE: Returns the current date.
SELECT CURDATE();

-- CURTIME: Returns the current time.
SELECT CURTIME();

-- DATE: Extracts the date part of a date or datetime expression.
SELECT DATE(hire_date) FROM employees;

-- YEAR: Returns the year part for a given date.
SELECT hire_date, YEAR(hire_date) AS hire_year FROM employees;

-- MONTH: Returns the month part for a given date.
SELECT hire_date, MONTH(hire_date) AS hire_month FROM employees;

-- DAY: Returns the day of the month for a given date.
SELECT hire_date, DAY(hire_date) AS hire_day FROM employees;

-- DATEDIFF: Returns the number of days between two dates.
SELECT DATEDIFF(end_date, start_date) AS project_duration FROM projects;
