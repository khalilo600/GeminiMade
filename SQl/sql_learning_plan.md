# SQL Learning Plan

This plan will guide you through the fundamentals of SQL. We will cover:

1.  **Data Definition Language (DDL):** Creating and managing database structure.
2.  **Data Manipulation Language (DML):** Adding, retrieving, updating, and deleting data.
3.  **Data Query Language (DQL):** Advanced data retrieval.
4.  **Data Control Language (DCL):** Managing user access.
5.  **Transaction Control Language (TCL):** Managing changes to the database.

## Example Tables

We will use the following tables for our examples:

*   `employees`
*   `departments`
*   `projects`

## 1. Data Definition Language (DDL)

DDL commands are used to define and manage the structure of your database and tables.

### `CREATE TABLE`

*   **Command:** `CREATE TABLE table_name (column1 datatype, column2 datatype, ...);`
*   **Layman's Term:** It's like creating a new spreadsheet with specific columns. You decide what to name the columns and what kind of information they'll hold (e.g., text, numbers, dates).

### Data Types

*   **`INT`**:  For whole numbers (e.g., 1, 100, -5).
*   **`VARCHAR(n)`**: For text with a maximum length of 'n' characters (e.g., 'Hello', 'John Doe').
*   **`DATE`**: For dates (e.g., '2025-10-26').

### Constraints

Constraints are rules to ensure data integrity.

*   **`PRIMARY KEY`**:
    *   **Layman's Term:** This is the unique identifier for each row in a table, like a student ID number. It can't be empty and must be unique.
*   **`FOREIGN KEY`**:
    *   **Layman's Term:** This creates a link between two tables. It's like having a "department ID" in the `employees` table that refers to a specific department in the `departments` table. This ensures that you can't assign an employee to a department that doesn't exist.
*   **`NOT NULL`**:
    *   **Layman's Term:** This means a column cannot have an empty value. For example, you might require every employee to have a last name.
*   **`UNIQUE`**:
    *   **Layman's Term:** This ensures that all values in a column are different. For example, you wouldn't want two employees to have the same email address.

## 4. Data Control Language (DCL)

DCL commands are used to control access to data in the database.

### `GRANT`

*   **Command:** `GRANT privilege_name ON object_name TO user_name;`
*   **Layman's Term:** This is like giving someone permission to view or edit your spreadsheet. You can control who has access to what.

### `REVOKE`

*   **Command:** `REVOKE privilege_name ON object_name FROM user_name;`
*   **Layman's Term:** This is for taking away permissions that you have granted.

## 7. Advanced SQL Concepts

### Database Normalization

*   **Layman's Term:** Normalization is the process of organizing your database to reduce data redundancy and improve data integrity. In simple terms, it's about making sure that you don't store the same information in multiple places and that your data is organized logically.

#### Normal Forms

*   **First Normal Form (1NF):**
    *   **Rule:** Each column in a table must hold atomic (indivisible) values, and each column must have a unique name.
    *   **Layman's Term:** You can't have multiple values in a single cell. For example, you shouldn't store a list of phone numbers in a single `phone_number` column.

*   **Second Normal Form (2NF):**
    *   **Rule:** The table must be in 1NF, and all non-key attributes must be fully functional on the primary key.
    *   **Layman's Term:** This applies to tables with composite primary keys. It means that every non-key column must depend on the whole primary key, not just part of it.

*   **Third Normal Form (3NF):**
    *   **Rule:** The table must be in 2NF, and all attributes must be dependent only on the primary key, not on other non-key attributes.
    *   **Layman's Term:** You shouldn't store information in a table that isn't directly related to the primary key. For example, in the `employees` table, you shouldn't store the `department_name` because it depends on the `department_id`, not the `employee_id`.
