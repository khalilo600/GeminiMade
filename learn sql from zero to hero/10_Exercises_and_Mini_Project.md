
# 10: Exercises & Mini-Project

This section provides sample data and exercises to practice the SQL concepts covered in the previous lessons.

---

## Setup: Sample Data

First, let's define and populate some tables. You can run these `CREATE` and `INSERT` statements in your SQL environment to get started.

```sql
-- Create Departments Table
CREATE TABLE Departments (
    DepartmentID INT PRIMARY KEY,
    DepartmentName VARCHAR(50) NOT NULL
);

-- Create Employees Table
CREATE TABLE Employees (
    EmployeeID INT PRIMARY KEY,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    Email VARCHAR(100) UNIQUE,
    HireDate DATE,
    DepartmentID INT,
    Salary DECIMAL(10, 2),
    FOREIGN KEY (DepartmentID) REFERENCES Departments(DepartmentID)
);

-- Insert Data
INSERT INTO Departments (DepartmentID, DepartmentName) VALUES
(1, 'Engineering'),
(2, 'Sales'),
(3, 'Human Resources'),
(4, 'Marketing');

INSERT INTO Employees (EmployeeID, FirstName, LastName, Email, HireDate, DepartmentID, Salary) VALUES
(1, 'Alice', 'Johnson', 'alice.j@example.com', '2020-05-10', 1, 80000.00),
(2, 'Bob', 'Smith', 'bob.s@example.com', '2019-03-15', 2, 60000.00),
(3, 'Charlie', 'Brown', 'charlie.b@example.com', '2021-11-01', 1, 95000.00),
(4, 'Diana', 'Prince', 'diana.p@example.com', '2018-08-22', 3, 75000.00),
(5, 'Ethan', 'Hunt', 'ethan.h@example.com', '2022-01-30', 2, 62000.00),
(6, 'Fiona', 'Glenanne', 'fiona.g@example.com', '2021-07-19', 1, 120000.00),
(7, 'George', 'Lucas', 'george.l@example.com', '2023-02-11', 4, 55000.00),
(8, 'Hannah', 'Montana', 'hannah.m@example.com', '2022-09-05', 2, 58000.00);

```

---

## Exercises

Try to solve the following problems using the tables above.

### Basic Queries (Lessons 2 & 3)

1.  Write a query to select the `FirstName`, `LastName`, and `Salary` of all employees.
2.  Write a query to find all employees who work in the 'Sales' department (DepartmentID 2).
3.  Write a query to find all employees whose salary is greater than $70,000.
4.  Write a query to get all employees hired after January 1st, 2021, and sort them by `HireDate` in descending order.
5.  Find all employees whose last name is 'Smith' or 'Brown'.

### Joins (Lesson 4)

6.  Write a query to list each employee's `FirstName` and their `DepartmentName`. Use a `JOIN`.
7.  List all departments and the number of employees in each. Use a `LEFT JOIN` to ensure all departments are listed, even if they have no employees.

### Aggregate Functions (Lesson 7)

8.  What is the average salary of all employees?
9.  What is the total salary expense for the 'Engineering' department?
10. Write a query to find the number of employees in each department. The result should show `DepartmentName` and `EmployeeCount`.
11. Find the departments that have more than 2 employees.

### Subqueries & CTEs (Lessons 8 & 9)

12. Find the employees who earn more than the average salary of all employees. Use a subquery.
13. **(Challenge)** Use a CTE to first find the total salary for each department, then join this CTE back to the `Departments` table to show the `DepartmentName` and its `TotalSalary`.

### Data Manipulation (Lesson 5)

14. `INSERT` a new department called 'Finance' with `DepartmentID` 5.
15. `UPDATE` the salary of employee `Bob Smith` to $65,000.
16. `DELETE` the employee `George Lucas`.

---

## Mini-Project Idea

To combine everything you've learned, try to build a simple project tracking system.

1.  **`CREATE` a `Projects` table:**
    *   `ProjectID` (INT, Primary Key)
    *   `ProjectName` (VARCHAR)
    *   `StartDate` (DATE)
    *   `Deadline` (DATE)
    *   `LeadEmployeeID` (INT, Foreign Key to `Employees`)

2.  **`CREATE` a linking table `EmployeeProjects`:**
    *   `EmployeeID` (INT, Foreign Key)
    *   `ProjectID` (INT, Foreign Key)
    *   This handles a many-to-many relationship (one employee can be on many projects, one project can have many employees).

3.  **Populate your new tables with `INSERT` statements.**

4.  **Write queries to answer questions like:**
    *   Which employees are working on the 'Website Redesign' project?
    *   How many projects is 'Alice Johnson' assigned to?
    *   What projects are due next month?
    *   Who is the lead for each project?

Good luck!
