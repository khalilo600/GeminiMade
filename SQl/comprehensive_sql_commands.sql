-- ====================================================================
-- Comprehensive SQL Commands
-- ====================================================================

-- This file contains a comprehensive list of SQL commands, from basic
-- table creation to advanced queries. Each command is accompanied by
-- comments and explanations to help you understand its purpose.

-- ====================================================================
-- Data Definition Language (DDL)
-- ====================================================================

-- DDL commands are used to define and manage the structure of your
-- database and tables.

-- --------------------------------------------------------------------
-- Create the departments table
-- --------------------------------------------------------------------
-- This table stores information about the different departments in a company.
CREATE TABLE departments (
    department_id INT PRIMARY KEY,  -- Unique identifier for each department
    department_name VARCHAR(50) NOT NULL -- Name of the department (cannot be empty)
);

-- --------------------------------------------------------------------
-- Create the employees table
-- --------------------------------------------------------------------
-- This table stores information about employees and is linked to the
-- departments table.
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,      -- Unique identifier for each employee
    first_name VARCHAR(50) NOT NULL,  -- Employee's first name (cannot be empty)
    last_name VARCHAR(50) NOT NULL,   -- Employee's last name (cannot be empty)
    email VARCHAR(100) UNIQUE,        -- Employee's email address (must be unique)
    hire_date DATE,                   -- Date the employee was hired
    job_title VARCHAR(50),            -- Employee's job title
    department_id INT,                -- ID of the department the employee belongs to
    FOREIGN KEY (department_id) REFERENCES departments(department_id) -- Link to the departments table
);

-- --------------------------------------------------------------------
-- Create the projects table
-- --------------------------------------------------------------------
-- This table stores information about the various projects.
CREATE TABLE projects (
    project_id INT PRIMARY KEY,        -- Unique identifier for each project
    project_name VARCHAR(100) NOT NULL, -- Name of the project (cannot be empty)
    start_date DATE,                   -- Date the project started
    end_date DATE                      -- Date the project is expected to end
);

-- --------------------------------------------------------------------
-- Create the employee_projects linking table
-- --------------------------------------------------------------------
-- This table creates a many-to-many relationship between employees and
-- projects, allowing an employee to be assigned to multiple projects
-- and a project to have multiple employees.
CREATE TABLE employee_projects (
    employee_id INT,  -- ID of the employee
    project_id INT,   -- ID of the project
    PRIMARY KEY (employee_id, project_id), -- Composite primary key to ensure unique employee-project pairs
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id), -- Link to the employees table
    FOREIGN KEY (project_id) REFERENCES projects(project_id)   -- Link to the projects table
);

-- ====================================================================
-- Data Manipulation Language (DML)
-- ====================================================================

-- DML commands are used to manage the data within your tables.

-- --------------------------------------------------------------------
-- Insert data into the departments table
-- --------------------------------------------------------------------
INSERT INTO departments (department_id, department_name) VALUES
(1, 'Human Resources'),
(2, 'Engineering'),
(3, 'Marketing');

-- --------------------------------------------------------------------
-- Insert data into the employees table
-- --------------------------------------------------------------------
INSERT INTO employees (employee_id, first_name, last_name, email, hire_date, job_title, department_id) VALUES
(1, 'John', 'Doe', 'john.doe@example.com', '2023-01-15', 'HR Manager', 1),
(2, 'Jane', 'Smith', 'jane.smith@example.com', '2022-03-10', 'Software Engineer', 2),
(3, 'Peter', 'Jones', 'peter.jones@example.com', '2023-05-20', 'Marketing Specialist', 3),
(4, 'Mary', 'Williams', 'mary.williams@example.com', '2022-08-01', 'Software Engineer', 2),
(5, 'David', 'Brown', 'david.brown@example.com', '2023-10-02', 'HR Assistant', 1);

-- --------------------------------------------------------------------
-- Insert data into the projects table
-- --------------------------------------------------------------------
INSERT INTO projects (project_id, project_name, start_date, end_date) VALUES
(1, 'Project A', '2023-02-01', '2023-07-31'),
(2, 'Project B', '2023-04-15', '2023-12-31'),
(3, 'Project C', '2023-09-01', '2024-03-31');

-- --------------------------------------------------------------------
-- Insert data into the employee_projects table
-- --------------------------------------------------------------------
INSERT INTO employee_projects (employee_id, project_id) VALUES
(1, 1),
(2, 1),
(2, 2),
(3, 2),
(4, 3),
(5, 1);

-- ====================================================================
-- Basic Queries
-- ====================================================================

-- --------------------------------------------------------------------
-- 1. Find the 10 most recently hired employees
-- --------------------------------------------------------------------
-- This query selects all columns (*) from the employees table,
-- orders the results by the hire_date in descending order (newest first),
-- and limits the output to the top 10 rows.
SELECT * 
FROM employees 
ORDER BY hire_date DESC 
LIMIT 10;

-- --------------------------------------------------------------------
-- 2. Count the number of employees in each department
-- --------------------------------------------------------------------
-- This query counts the number of employees in each department.
-- It groups the rows by department_id, counts the number of employees
-- in each group, and then orders the results by the employee count
-- in descending order.
SELECT 
    department_id, 
    COUNT(*) AS num_employees -- COUNT(*) counts all rows in each group
FROM 
    employees 
GROUP BY 
    department_id 
ORDER BY 
    num_employees DESC;

-- --------------------------------------------------------------------
-- 3. Find all employees with a specific job title (e.g., 'Manager')
-- --------------------------------------------------------------------
-- This query selects all employees who have the job title 'Manager'.
-- The WHERE clause is used to filter the results.
SELECT * 
FROM employees 
WHERE job_title = 'Manager';

-- --------------------------------------------------------------------
-- 4. Find all employees whose last name starts with a specific letter (e.g., 'S')
-- --------------------------------------------------------------------
-- This query uses the LIKE operator to find all employees whose last
-- name starts with the letter 'S'. The '%' is a wildcard character
-- that matches any sequence of characters.
SELECT * 
FROM employees 
WHERE last_name LIKE 'S%';

-- --------------------------------------------------------------------
-- 5. Get the top 5 oldest employees
-- --------------------------------------------------------------------
-- This query is similar to query #1, but it orders the results by the
-- hire_date in ascending order (oldest first) to find the employees
-- with the earliest hire dates.
SELECT * 
FROM employees 
ORDER BY hire_date ASC 
LIMIT 5;

-- --------------------------------------------------------------------
-- 6. Find all employees who are not in a specific department (e.g., department_id 1)
-- --------------------------------------------------------------------
-- This query uses the not equal operator (!=) to find all employees
-- who are not in department with ID 1.
SELECT * 
FROM employees 
WHERE department_id != 1;

-- ====================================================================
-- Advanced Queries (Joins and Subqueries)
-- ====================================================================

-- --------------------------------------------------------------------
-- 1. Get a list of all employees and their department name
-- --------------------------------------------------------------------
-- This query joins the employees table (aliased as 'e') with the
-- departments table (aliased as 'd') on the department_id column.
-- This allows you to retrieve the department name for each employee.
SELECT 
    e.first_name, 
    e.last_name, 
    d.department_name
FROM 
    employees e
INNER JOIN 
    departments d ON e.department_id = d.department_id;

-- --------------------------------------------------------------------
-- 2. Get a list of all employees and the projects they are working on
-- --------------------------------------------------------------------
-- This query joins three tables: employees, employee_projects, and
-- projects. This allows you to see which employees are working on
-- which projects.
SELECT
    e.first_name,
    e.last_name,
    p.project_name
FROM
    employees e
JOIN
    employee_projects ep ON e.employee_id = ep.employee_id
JOIN
    projects p ON ep.project_id = p.project_id;

-- --------------------------------------------------------------------
-- 3. Find all employees who work in the 'Engineering' department (using a subquery)
-- --------------------------------------------------------------------
-- This query uses a subquery to first find the department_id for the
-- 'Engineering' department, and then uses that ID to find all
-- employees in that department.
SELECT first_name, last_name
FROM employees
WHERE department_id = (SELECT department_id FROM departments WHERE department_name = 'Engineering');

-- ====================================================================
-- Other Advanced SQL Concepts
-- ====================================================================

-- --------------------------------------------------------------------
-- Window Function: Rank employees in each department by their hire date
-- --------------------------------------------------------------------
-- This query uses the RANK() window function to assign a rank to each
-- employee within their department based on their hire date. The
-- PARTITION BY clause divides the rows into partitions (in this case,
-- by department), and the ORDER BY clause sorts the rows within each
-- partition.
SELECT
    first_name,
    last_name,
    d.department_name,
    hire_date,
    RANK() OVER (PARTITION BY d.department_name ORDER BY hire_date) AS rank_in_department
FROM
    employees e
JOIN
    departments d ON e.department_id = d.department_id;

-- --------------------------------------------------------------------
-- Indexing: Create an index on the `department_id` column of the `employees` table
-- --------------------------------------------------------------------
-- An index is a performance-tuning method of allowing faster retrieval
-- of records. This command creates an index on the department_id
-- column of the employees table, which will speed up queries that
-- filter or join on this column.
CREATE INDEX idx_employees_department_id ON employees (department_id);

-- --------------------------------------------------------------------
-- View: Create a view that shows the employees in the 'Engineering' department
-- --------------------------------------------------------------------
-- A view is a virtual table based on the result-set of an SQL
-- statement. This view, named 'engineering_employees', will show all
-- the employees in the Engineering department. You can then query this
-- view as if it were a regular table.
CREATE VIEW engineering_employees AS
SELECT
    e.first_name,
    e.last_name,
    e.email,
    e.job_title
FROM
    employees e
JOIN
    departments d ON e.department_id = d.department_id
WHERE
    d.department_name = 'Engineering';

-- --------------------------------------------------------------------
-- Stored Procedure: Create a stored procedure to get all employees in a specific department
-- --------------------------------------------------------------------
-- A stored procedure is a prepared SQL code that you can save, so the
-- code can be reused over and over again. This procedure, named
-- 'GetEmployeesByDepartment', takes a department name as input and
-- returns all the employees in that department.
CREATE PROCEDURE GetEmployeesByDepartment (IN departmentName VARCHAR(50))
BEGIN
    SELECT
        e.first_name,
        e.last_name,
        e.email,
        e.job_title
    FROM
        employees e
    JOIN
        departments d ON e.department_id = d.department_id
    WHERE
        d.department_name = departmentName;
END;

-- --------------------------------------------------------------------
-- Trigger: Create a trigger that logs a message before a new employee is inserted into the `employees` table
-- --------------------------------------------------------------------
-- A trigger is a special type of stored procedure that automatically
-- runs when an event occurs in the database. This trigger, named
-- 'before_employee_insert', will run before a new row is inserted
-- into the employees table and will signal a message.
CREATE TRIGGER before_employee_insert
BEFORE INSERT ON employees
FOR EACH ROW
BEGIN
    -- In a real-world scenario, you might insert this into a log table
    -- For this example, we'll just signal a message
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'New employee is about to be inserted.';
END;

-- --------------------------------------------------------------------
-- Common Table Expression (CTE): Use a CTE to get the employees who work on 'Project A'
-- --------------------------------------------------------------------
-- A CTE is a temporary named result set that you can reference within a
-- SELECT, INSERT, UPDATE, or DELETE statement. This CTE, named
-- 'ProjectA_Employees', gets the IDs of all employees working on
-- 'Project A', and then the main query joins this CTE with the
-- employees table to get the employees' names.
WITH ProjectA_Employees AS (
    SELECT employee_id
    FROM employee_projects
    WHERE project_id = (SELECT project_id FROM projects WHERE project_name = 'Project A')
)
SELECT e.first_name, e.last_name
FROM employees e
JOIN ProjectA_Employees pae ON e.employee_id = pae.employee_id;

-- --------------------------------------------------------------------
-- User-Defined Function (UDF): Create a function that takes an employee's ID and returns their full name
-- --------------------------------------------------------------------
-- A UDF is a function that you can create yourself to perform a
-- specific task. This function, named 'GetEmployeeFullName', takes an
-- employee ID as input and returns the employee's full name.
CREATE FUNCTION GetEmployeeFullName (employeeId INT)
RETURNS VARCHAR(100)
DETERMINISTIC
BEGIN
    DECLARE fullName VARCHAR(100);
    SELECT CONCAT(first_name, ' ', last_name) INTO fullName
    FROM employees
    WHERE employee_id = employeeId;
    RETURN fullName;
END;
