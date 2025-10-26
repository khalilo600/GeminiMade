# SQLAlchemy Learning Tutorial

This directory contains a Python script (`sqlalchemy_tutorial.py`) designed to introduce you to using SQL with Python via SQLAlchemy Core. It demonstrates how to connect to a database, define table schemas, load data from CSVs, and perform various SQL operations.

## Prerequisites

Before running the script, you need to have Python installed and install SQLAlchemy:

```bash
pip install SQLAlchemy
```

## How to Run the Tutorial

1.  **Ensure Data is Available:** Make sure the `sql_learning_data` directory (which contains the CSV files) is located in the parent directory relative to this `sqlalchemy_learning` directory. If you followed the previous steps, it should be there.

2.  **Navigate to the Directory:** Open your terminal or command prompt and navigate to this `sqlalchemy_learning` directory:
    ```bash
    cd /path/to/your/project/sqlalchemy_learning
    ```

3.  **Execute the Script:** Run the Python script:
    ```bash
    python sqlalchemy_tutorial.py
    ```

## What the Script Does

The `sqlalchemy_tutorial.py` script performs the following actions:

1.  **Database Connection:** Connects to a **file-based SQLite database** named `sql_learning.db`. This database file will be created in the same directory as the script and will persist after the script finishes running. This allows you to inspect the database with a SQLite browser if you wish.

2.  **Table Definition:** Defines the schema for the following tables using SQLAlchemy Core's `Table` and `MetaData` objects:
    *   `departments`
    *   `employees`
    *   `projects`
    *   `employee_projects`
    *   `orders`
    *   `order_details`

3.  **Table Creation:** Drops existing tables (if any) and then creates these tables in the connected SQLite database, ensuring a clean slate for each run.

4.  **Data Loading:** Reads data from the CSV files located in the `sql_learning_data` directory and inserts it into the corresponding tables. It includes robust type conversion for dates and numbers.

5.  **Extensive SQL Operations Demonstration:** Executes and prints the results of a wide range of SQL operations using SQLAlchemy Core's expression language, covering:
    *   **`SELECT`:** Basic selection, specific columns, filtering (`WHERE`, `BETWEEN`), `DISTINCT`, `ORDER BY`, `LIMIT`.
    *   **`JOIN`:** `INNER JOIN` and `OUTER JOIN` to combine data from multiple tables.
    *   **`GROUP BY` and Aggregate Functions:** `COUNT`, `SUM`, `HAVING` for summarizing data.
    *   **Subqueries:** Using subqueries in `WHERE` clauses (`IN`, `NOT IN`) and in `SELECT` lists (scalar subqueries).
    *   **`CASE` Expressions:** Demonstrating conditional logic within `SELECT` statements.
    *   **`INSERT`:** Adding single and multiple new records.
    *   **`UPDATE`:** Modifying existing records based on conditions.
    *   **`DELETE`:** Removing records based on conditions.

## Learning Points

*   **SQLAlchemy Core:** Understand how to define database schema and interact with the database using SQL-like expressions in Python.
*   **Persistent Database:** Learn to work with a file-based database that retains data between runs.
*   **Robust Data Loading:** See how to programmatically load data from external files (CSVs) into a database with type handling.
*   **Comprehensive CRUD Operations:** Observe Create, Read, Update, and Delete operations with extensive examples in a Python context.
*   **Advanced SQL Concepts:** Practice `JOIN` types, `GROUP BY` with `HAVING`, subqueries, and `CASE` expressions.
*   **Relational Concepts:** Reinforce understanding of joins, aggregation, and filtering across related tables.

This tutorial provides a hands-on way to bridge your SQL knowledge with Python programming, offering a powerful toolset for data management and analysis.