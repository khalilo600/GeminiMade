
# 02: Basic Queries with SELECT

Now that we understand the basics of databases, let's learn how to retrieve data. The most fundamental and common command in SQL is `SELECT`.

## The `SELECT` Statement

The `SELECT` statement is used to query the database and retrieve data that matches criteria that you specify.

### Syntax

The basic syntax of a `SELECT` statement is:

```sql
SELECT column1, column2, ...
FROM table_name;
```

*   `SELECT` specifies the columns you want to retrieve.
*   `FROM` specifies the table you want to retrieve the data from.

--- 

### Retrieving All Columns

If you want to retrieve all columns from a table, you can use the asterisk (`*`) wildcard character.

**Example:**
To select all columns from our `Users` table:

```sql
SELECT *
FROM Users;
```

**Result:**

| UserID | FirstName | LastName | Email             |
|--------|-----------|----------|-------------------|
| 1      | John      | Doe      | john.doe@email.com|
| 2      | Jane      | Smith    | jane.s@email.com  |
| 3      | Peter     | Jones    | p.jones@email.com |


--- 

### Retrieving Specific Columns

To select only specific columns, list their names after the `SELECT` keyword.

**Example:**
To select only the `FirstName` and `Email` of all users:

```sql
SELECT FirstName, Email
FROM Users;
```

**Result:**

| FirstName | Email             |
|-----------|-------------------|
| John      | john.doe@email.com|
| Jane      | jane.s@email.com  |
| Peter     | p.jones@email.com |


--- 

## The `WHERE` Clause

The `WHERE` clause is used to filter records. It extracts only those records that fulfill a specified condition.

### Syntax

```sql
SELECT column1, column2, ...
FROM table_name
WHERE condition;
```

**Example:**
To select the user who has the `UserID` of 2:

```sql
SELECT *
FROM Users
WHERE UserID = 2;
```

**Result:**

| UserID | FirstName | LastName | Email            |
|--------|-----------|----------|------------------|
| 2      | Jane      | Smith    | jane.s@email.com |


--- 

## Using Aliases with `AS`

You can rename a column in the result set using the `AS` keyword. This is called an alias. This is useful for making column names in your query results more readable.

**Example:**

```sql
SELECT FirstName AS Name, Email AS ContactEmail
FROM Users;
```

**Result:**

| Name  | ContactEmail      |
|-------|-------------------|
| John  | john.doe@email.com|
| Jane  | jane.s@email.com  |
| Peter | p.jones@email.com |


In the next lesson, we'll explore more advanced filtering and sorting techniques to refine our queries further.

