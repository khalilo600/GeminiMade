
# SQL Learning Datasets

This directory contains sample CSV files designed to help you learn and practice various SQL queries. These datasets represent common relational database scenarios, allowing you to practice `SELECT`, `WHERE`, `JOIN`, `GROUP BY`, `ORDER BY`, subqueries, and more.

## Datasets

### 1. `departments.csv`

**Description:** Contains information about company departments.

**Columns:**
- `DepartmentID`: Unique identifier for each department (Primary Key).
- `DepartmentName`: Name of the department.

### 2. `employees.csv`

**Description:** Contains employee details, including their assigned department and salary.

**Columns:**
- `EmployeeID`: Unique identifier for each employee (Primary Key).
- `FirstName`: Employee's first name.
- `LastName`: Employee's last name.
- `Email`: Employee's email address.
- `HireDate`: Date the employee was hired (YYYY-MM-DD).
- `Salary`: Employee's annual salary.
- `DepartmentID`: Foreign Key linking to `departments.csv`.

### 3. `projects.csv`

**Description:** Contains details about various company projects.

**Columns:**
- `ProjectID`: Unique identifier for each project (Primary Key).
- `ProjectName`: Name of the project.
- `StartDate`: Project start date (YYYY-MM-DD).
- `EndDate`: Project end date (YYYY-MM-DD).
- `Budget`: Project budget.

### 4. `employee_projects.csv`

**Description:** A linking table showing which employees are assigned to which projects (Many-to-Many relationship).

**Columns:**
- `AssignmentID`: Unique identifier for each assignment (Primary Key).
- `EmployeeID`: Foreign Key linking to `employees.csv`.
- `ProjectID`: Foreign Key linking to `projects.csv`.

### 5. `orders.csv`

**Description:** Contains customer order information for a simple e-commerce scenario.

**Columns:**
- `OrderID`: Unique identifier for each order (Primary Key).
- `CustomerID`: Identifier for the customer who placed the order (can be linked to a conceptual `customers` table).
- `OrderDate`: Date the order was placed (YYYY-MM-DD).
- `TotalAmount`: Total amount of the order.

### 6. `order_details.csv`

**Description:** Contains the details of each item within an order.

**Columns:**
- `OrderDetailID`: Unique identifier for each order detail (Primary Key).
- `OrderID`: Foreign Key linking to `orders.csv`.
- `ProductID`: Identifier for the product ordered (can be linked to a conceptual `products` table).
- `Quantity`: Quantity of the product ordered.
- `UnitPrice`: Unit price of the product at the time of order.

## Suggested SQL Queries

Here are some example SQL queries you can practice with these datasets. You can import these CSVs into any SQL database (e.g., MySQL, PostgreSQL, SQL Server, SQLite) or use tools that support CSV import and SQL querying.

### Basic SELECT Statements

1.  **Select all employees:**
    ```sql
    SELECT * FROM employees;
    ```
2.  **Select specific columns from projects:**
    ```sql
    SELECT ProjectName, StartDate, Budget FROM projects;
    ```

### Filtering Data (WHERE Clause)

3.  **Employees with salary greater than 70000:**
    ```sql
    SELECT FirstName, LastName, Salary FROM employees WHERE Salary > 70000;
    ```
4.  **Projects started in 2023:**
    ```sql
    SELECT ProjectName, StartDate FROM projects WHERE StartDate BETWEEN '2023-01-01' AND '2023-12-31';
    ```
5.  **Orders with total amount between 100 and 300:**
    ```sql
    SELECT OrderID, OrderDate, TotalAmount FROM orders WHERE TotalAmount BETWEEN 100 AND 300;
    ```

### Sorting Data (ORDER BY Clause)

6.  **Employees ordered by LastName (ascending):**
    ```sql
    SELECT FirstName, LastName FROM employees ORDER BY LastName ASC;
    ```
7.  **Projects ordered by Budget (descending):**
    ```sql
    SELECT ProjectName, Budget FROM projects ORDER BY Budget DESC;
    ```

### Joining Tables (JOIN Clause)

8.  **Employees with their Department Names:**
    ```sql
    SELECT e.FirstName, e.LastName, d.DepartmentName
    FROM employees AS e
    JOIN departments AS d ON e.DepartmentID = d.DepartmentID;
    ```
9.  **Projects and the Employees assigned to them:**
    ```sql
    SELECT p.ProjectName, e.FirstName, e.LastName
    FROM projects AS p
    JOIN employee_projects AS ep ON p.ProjectID = ep.ProjectID
    JOIN employees AS e ON ep.EmployeeID = e.EmployeeID;
    ```
10. **Order details including product quantity and unit price:**
    ```sql
    SELECT o.OrderID, od.ProductID, od.Quantity, od.UnitPrice
    FROM orders AS o
    JOIN order_details AS od ON o.OrderID = od.OrderID;
    ```

### Aggregation (GROUP BY, Aggregate Functions)

11. **Count of employees in each department:**
    ```sql
    SELECT d.DepartmentName, COUNT(e.EmployeeID) AS NumberOfEmployees
    FROM departments AS d
    LEFT JOIN employees AS e ON d.DepartmentID = e.DepartmentID
    GROUP BY d.DepartmentName;
    ```
12. **Total salary per department:**
    ```sql
    SELECT d.DepartmentName, SUM(e.Salary) AS TotalSalary
    FROM departments AS d
    JOIN employees AS e ON d.DepartmentID = e.DepartmentID
    GROUP BY d.DepartmentName;
    ```
13. **Average budget per project:**
    ```sql
    SELECT AVG(Budget) AS AverageProjectBudget FROM projects;
    ```
14. **Total amount for each order:**
    ```sql
    SELECT OrderID, SUM(Quantity * UnitPrice) AS OrderTotal
    FROM order_details
    GROUP BY OrderID;
    ```

### Subqueries and Advanced Filtering

15. **Employees who work on more than 1 project:**
    ```sql
    SELECT FirstName, LastName
    FROM employees
    WHERE EmployeeID IN (
        SELECT EmployeeID
        FROM employee_projects
        GROUP BY EmployeeID
        HAVING COUNT(ProjectID) > 1
    );
    ```
16. **Departments with no employees:**
    ```sql
    SELECT DepartmentName
    FROM departments
    WHERE DepartmentID NOT IN (SELECT DISTINCT DepartmentID FROM employees);
    ```

### Data Modification (INSERT, UPDATE, DELETE - Conceptual)

*   **INSERT (Add a new department):**
    ```sql
    INSERT INTO departments (DepartmentID, DepartmentName)
    VALUES (6, 'Research & Development');
    ```
*   **UPDATE (Increase salary for employees in Sales):**
    ```sql
    UPDATE employees
    SET Salary = Salary * 1.05
    WHERE DepartmentID = (SELECT DepartmentID FROM departments WHERE DepartmentName = 'Sales');
    ```
*   **DELETE (Remove a project):**
    ```sql
    DELETE FROM projects WHERE ProjectID = 1;
    ```
    **Note:** Always be careful with `UPDATE` and `DELETE` statements, especially on real data.
