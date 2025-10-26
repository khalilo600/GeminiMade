
# 01: Introduction to SQL and Databases

## What is a Database?

A database is a structured collection of data. Think of it like a highly organized digital filing cabinet. Instead of storing papers in folders, you store data in tables. This organization makes it easy to manage, access, and update large amounts of information efficiently.

There are two main types of databases:
1.  **Relational Databases (SQL):** Data is stored in tables, and the relationships between data in different tables are defined. They use SQL (Structured Query Language). Examples: MySQL, PostgreSQL, SQL Server, Oracle.
2.  **Non-Relational Databases (NoSQL):** Data is stored in a format other than tables, such as documents, key-value pairs, or graphs. They are more flexible and scalable for certain types of data. Examples: MongoDB, Redis, Cassandra.

## What is SQL?

SQL stands for **Structured Query Language**. It is the standard language used to communicate with and manage relational databases.

With SQL, you can:
*   **Query Data:** Ask the database to retrieve specific information.
*   **Insert Data:** Add new records to the database.
*   **Update Data:** Modify existing records.
*   **Delete Data:** Remove records.
*   **Manage the Database Schema:** Create and modify the structure of the database itself (e.g., create tables, define relationships).

## Key Concepts

*   **Table:** A collection of related data held in a table format within a database. It consists of columns and rows.
*   **Column (or Field):** A vertical entity in a table that contains all information of one specific type in a table (e.g., a `FirstName` column).
*   **Row (or Record):** A horizontal entity in a table, representing a single entry or item (e.g., all the information about one specific customer).
*   **Primary Key:** A column (or set of columns) that uniquely identifies each row in a table. It cannot have null values.
*   **Foreign Key:** A key used to link two tables together. It is a field (or collection of fields) in one table that refers to the Primary Key in another table.

## Example

Imagine a simple `Users` table:

| UserID (Primary Key) | FirstName | LastName  | Email             |
| -------------------- | --------- | --------- | ----------------- |
| 1                    | John      | Doe       | john.doe@email.com|
| 2                    | Jane      | Smith     | jane.s@email.com  |
| 3                    | Peter     | Jones     | p.jones@email.com |

In the next lesson, we will learn how to write our first query to retrieve data from a table like this one.
