
# 05: Data Manipulation Language (DML)

So far, we've focused on querying data. Now, let's learn how to modify the data in our tables. The SQL commands for this are `INSERT`, `UPDATE`, and `DELETE`.

These commands are collectively known as Data Manipulation Language (DML).

**Warning:** Be very careful with these commands, especially `UPDATE` and `DELETE`. Without a `WHERE` clause, they will affect **all rows** in the table. Always consider running a `SELECT` query with your `WHERE` clause first to ensure you are targeting the correct rows.

---

## `INSERT INTO` - Adding New Data

The `INSERT INTO` statement is used to add new rows of data to a table.

### Syntax

There are two common ways to write it.

1.  **Specify both the column names and the values to be inserted:**

    ```sql
    INSERT INTO table_name (column1, column2, column3, ...)
    VALUES (value1, value2, value3, ...);
    ```

2.  **Add values for all columns of the table:**
    If you are adding values for all the columns in the table, you do not need to specify the column names. However, the order of the values must be the same as the order of the columns in the table.

    ```sql
    INSERT INTO table_name
    VALUES (value1, value2, value3, ...);
    ```

**Example:** Add a new user to the `Users` table.

```sql
INSERT INTO Users (UserID, FirstName, LastName, Email)
VALUES (4, 'Alice', 'Wonderland', 'alice.w@email.com');
```

After running this, the `Users` table would look like this:

| UserID | FirstName | LastName   | Email               |
|--------|-----------|------------|---------------------|
| 1      | John      | Doe        | john.doe@email.com  |
| 2      | Jane      | Smith      | jane.s@email.com    |
| 3      | Peter     | Jones      | p.jones@email.com   |
| 4      | Alice     | Wonderland | alice.w@email.com   |


---

## `UPDATE` - Modifying Existing Data

The `UPDATE` statement is used to modify existing records in a table.

### Syntax

```sql
UPDATE table_name
SET column1 = value1, column2 = value2, ...
WHERE condition;
```

The `WHERE` clause is crucial! It specifies which record or records should be updated. If you omit it, all records in the table will be updated.

**Example:** Update Peter Jones's email address.

```sql
UPDATE Users
SET Email = 'peter.jones@newemail.com'
WHERE UserID = 3;
```

Now the row for `UserID` 3 will have the new email address.

---

## `DELETE` - Removing Data

The `DELETE` statement is used to delete existing records in a table.

### Syntax

```sql
DELETE FROM table_name
WHERE condition;
```

Just like `UPDATE`, the `WHERE` clause is critical. If you omit it, all records in the table will be deleted!

**Example:** Delete the user with `UserID` 4.

```sql
DELETE FROM Users
WHERE UserID = 4;
```

This will remove the row for Alice Wonderland from the `Users` table.


In the next lesson, we'll look at Data Definition Language (DDL), which allows us to create and manage the structure of the database itself.
