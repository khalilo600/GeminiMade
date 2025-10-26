
# 06: Data Definition Language (DDL)

Data Definition Language (DDL) is the subset of SQL used to create, modify, and delete database structures, but not the data itself. The main DDL commands are `CREATE`, `ALTER`, and `DROP`.

---

## `CREATE TABLE` - Creating a New Table

The `CREATE TABLE` statement is used to create a new table in your database.

### Syntax

The basic syntax involves specifying the table name and the definitions for each column, including the column's name and data type.

```sql
CREATE TABLE table_name (
    column1 datatype constraint,
    column2 datatype constraint,
    column3 datatype constraint,
   ....
);
```

### Common Data Types

*   `INT` or `INTEGER`: For whole numbers.
*   `VARCHAR(n)`: For variable-length strings with a maximum size of `n` characters.
*   `CHAR(n)`: For fixed-length strings of `n` characters.
*   `TEXT`: For long-form text strings.
*   `DATE`: For date values (e.g., 'YYYY-MM-DD').
*   `TIMESTAMP`: For date and time values.
*   `DECIMAL(p, s)` or `NUMERIC(p, s)`: For numbers with a fixed precision (`p`) and scale (`s`). Good for currency.
*   `BOOLEAN`: For `TRUE` or `FALSE` values.

### Constraints

Constraints are rules applied to the data in a column.

*   `NOT NULL`: Ensures that a column cannot have a `NULL` value.
*   `UNIQUE`: Ensures that all values in a column are different.
*   `PRIMARY KEY`: A combination of `NOT NULL` and `UNIQUE`. Uniquely identifies each row in a table.
*   `FOREIGN KEY`: Uniquely identifies a row/record in another table.
*   `DEFAULT value`: Sets a default value for a column when no value is specified.

**Example:** Let's create our `Users` table from scratch.

```sql
CREATE TABLE Users (
    UserID INT PRIMARY KEY,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    Email VARCHAR(100) UNIQUE NOT NULL,
    RegistrationDate DATE DEFAULT CURRENT_DATE
);
```

---

## `ALTER TABLE` - Modifying a Table

The `ALTER TABLE` statement is used to add, delete, or modify columns in an existing table. It can also be used to add and drop constraints.

### Syntax Examples

*   **Add a column:**
    ```sql
    ALTER TABLE table_name
    ADD column_name datatype;
    ```

*   **Drop a column:**
    ```sql
    ALTER TABLE table_name
    DROP COLUMN column_name;
    ```

*   **Modify a column's data type:**
    ```sql
    ALTER TABLE table_name
    ALTER COLUMN column_name TYPE new_datatype; -- (Syntax varies between DBs)
    ```

**Example:** Add a new column `PhoneNumber` to the `Users` table.

```sql
ALTER TABLE Users
ADD PhoneNumber VARCHAR(20);
```

---

## `DROP TABLE` - Deleting a Table

The `DROP TABLE` statement is used to delete an existing table in a database.

**Warning:** This action is irreversible. It will remove the table structure and all of its data permanently.

### Syntax

```sql
DROP TABLE table_name;
```

**Example:** Delete a table named `OldUsers`.

```sql
DROP TABLE OldUsers;
```

---

## `TRUNCATE TABLE`

`TRUNCATE TABLE` is another DDL command that quickly deletes all rows from a table, but the table structure remains.

*   It is much faster than `DELETE FROM table_name;` because it doesn't log each row deletion.
*   It cannot be rolled back in most database systems.

### Syntax

```sql
TRUNCATE TABLE table_name;
```

Next, we will explore aggregate functions to perform calculations on our data.
