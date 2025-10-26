
# 03: Filtering and Sorting Data

In the previous lesson, we introduced the `WHERE` clause for basic filtering. Now, let's dive deeper into the various operators you can use to create more powerful and specific queries. We'll also learn how to sort the results.

---

## Advanced Filtering with `WHERE`

### Comparison Operators

You can use these operators to compare values:

| Operator | Description              |
|----------|--------------------------|
| `=`      | Equal to                 |
| `!=` or `<>` | Not equal to             |
| `>`      | Greater than             |
| `<`      | Less than                |
| `>=`     | Greater than or equal to |
| `<=`     | Less than or equal to    |

**Example:** Find all users with a `UserID` greater than 1.
```sql
SELECT *
FROM Users
WHERE UserID > 1;
```

### Logical Operators

`AND`, `OR`, and `NOT` are used to combine multiple conditions.

*   `AND`: All conditions must be true.
*   `OR`: At least one of the conditions must be true.
*   `NOT`: Reverses the result of a condition.

**Example (`AND`):** Find the user with `FirstName` 'Jane' AND `LastName` 'Smith'.
```sql
SELECT *
FROM Users
WHERE FirstName = 'Jane' AND LastName = 'Smith';
```

**Example (`OR`):** Find users whose `LastName` is 'Doe' OR 'Jones'.
```sql
SELECT *
FROM Users
WHERE LastName = 'Doe' OR LastName = 'Jones';
```

### Other Useful Operators

*   `IN`: Allows you to specify multiple values in a `WHERE` clause. It's a shorthand for multiple `OR` conditions.
*   `BETWEEN`: Selects values within a given range. The values can be numbers, text, or dates.
*   `LIKE`: Used in a `WHERE` clause to search for a specified pattern in a column. Often used with wildcards.
    *   `%`: Represents zero, one, or multiple characters.
    *   `_`: Represents a single character.
*   `IS NULL`: Checks if a column has no value.

**Example (`IN`):**
```sql
SELECT *
FROM Users
WHERE LastName IN ('Doe', 'Jones');
```

**Example (`LIKE`):** Find any user whose email ends with `@email.com`.
```sql
SELECT *
FROM Users
WHERE Email LIKE '%@email.com';
```

**Example (`BETWEEN`):**
```sql
SELECT *
FROM Users
WHERE UserID BETWEEN 1 AND 2;
```

---

## Sorting Results with `ORDER BY`

The `ORDER BY` keyword is used to sort the result-set in ascending or descending order.

*   `ASC`: Ascending order (default).
*   `DESC`: Descending order.

### Syntax

```sql
SELECT column1, column2, ...
FROM table_name
ORDER BY column1, column2, ... ASC|DESC;
```

**Example:** Get all users, sorted by their `FirstName` in alphabetical order.

```sql
SELECT *
FROM Users
ORDER BY FirstName ASC;
```

**Result:**

| UserID | FirstName | LastName | Email             |
|--------|-----------|----------|-------------------|
| 2      | Jane      | Smith    | jane.s@email.com  |
| 1      | John      | Doe      | john.doe@email.com|
| 3      | Peter     | Jones    | p.jones@email.com |


**Example:** You can also sort by multiple columns.

```sql
-- Sort by LastName, then by FirstName if LastNames are the same
SELECT *
FROM Users
ORDER BY LastName, FirstName;
```

---

## Limiting Results

Different databases have different syntax for limiting the number of rows returned.

*   **MySQL / PostgreSQL:** Use the `LIMIT` clause.
*   **SQL Server:** Use the `TOP` keyword.
*   **Oracle:** Use `FETCH FIRST n ROWS ONLY`.

**Example (MySQL/PostgreSQL):** Get only the first 2 users.

```sql
SELECT *
FROM Users
LIMIT 2;
```

Next, we will learn how to combine data from multiple tables using `JOINs`.
