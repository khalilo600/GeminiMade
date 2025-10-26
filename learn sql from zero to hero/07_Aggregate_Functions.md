
# 07: Aggregate Functions and Grouping

Aggregate functions perform a calculation on a set of values and return a single value. They are often used with the `GROUP BY` clause to summarize data.

Let's use our `Users` and `Orders` tables again.

**`Users` Table**
| UserID | FirstName | LastName |
|--------|-----------|----------|
| 1      | John      | Doe      |
| 2      | Jane      | Smith    |
| 3      | Peter     | Jones    |

**`Orders` Table**
| OrderID | UserID | Amount |
|---------|--------|--------|
| 101     | 2      | 50.00  |
| 102     | 1      | 75.50  |
| 103     | 2      | 25.00  |

---

## Common Aggregate Functions

*   `COUNT()`: Counts the number of rows.
*   `SUM()`: Calculates the sum of a set of values.
*   `AVG()`: Calculates the average of a set of values.
*   `MIN()`: Gets the minimum value in a set.
*   `MAX()`: Gets the maximum value in a set.

### `COUNT()`

`COUNT(column_name)` returns the number of rows with non-null values in that column.
`COUNT(*)` returns the total number of rows in the table.

**Example:** How many orders have been placed?

```sql
SELECT COUNT(*)
FROM Orders;
```
**Result:** `3`

### `SUM()` and `AVG()`

These work with numeric columns.

**Example:** What is the total revenue from all orders?

```sql
SELECT SUM(Amount)
FROM Orders;
```
**Result:** `150.50`

**Example:** What is the average order amount?

```sql
SELECT AVG(Amount)
FROM Orders;
```
**Result:** `50.166...`

### `MIN()` and `MAX()`

These can be used on numeric, text, or date columns.

**Example:** What are the smallest and largest order amounts?

```sql
SELECT MIN(Amount), MAX(Amount)
FROM Orders;
```
**Result:** `25.00`, `75.50`

---

## `GROUP BY` - Grouping Data

The `GROUP BY` statement groups rows that have the same values in specified columns into summary rows. It is often used with aggregate functions to group the result-set by one or more columns.

### Syntax

```sql
SELECT column_name(s), aggregate_function(column_name)
FROM table_name
GROUP BY column_name(s);
```

**Example:** How many orders has each user placed?

```sql
SELECT UserID, COUNT(OrderID)
FROM Orders
GROUP BY UserID;
```

**Result:**

| UserID | COUNT(OrderID) |
|--------|----------------|
| 1      | 1              |
| 2      | 2              |

**Example:** What is the total amount spent by each user?

```sql
SELECT
    u.FirstName,
    u.LastName,
    SUM(o.Amount) AS TotalSpent
FROM Users AS u
JOIN Orders AS o ON u.UserID = o.UserID
GROUP BY u.UserID, u.FirstName, u.LastName; -- Group by all non-aggregated columns
```

**Result:**

| FirstName | LastName | TotalSpent |
|-----------|----------|------------|
| John      | Doe      | 75.50      |
| Jane      | Smith    | 75.00      |


---

## `HAVING` - Filtering Grouped Data

The `HAVING` clause was added to SQL because the `WHERE` keyword could not be used with aggregate functions. `HAVING` allows you to filter data based on the result of an aggregate function.

### Syntax

```sql
SELECT column_name(s), aggregate_function(column_name)
FROM table_name
GROUP BY column_name(s)
HAVING condition;
```

**Example:** Find users who have spent more than $75 in total.

```sql
SELECT
    u.FirstName,
    u.LastName,
    SUM(o.Amount) AS TotalSpent
FROM Users AS u
JOIN Orders AS o ON u.UserID = o.UserID
GROUP BY u.UserID, u.FirstName, u.LastName
HAVING SUM(o.Amount) > 75;
```

**Result:**

| FirstName | LastName | TotalSpent |
|-----------|----------|------------|
| John      | Doe      | 75.50      |


**Key Difference:**
*   `WHERE` filters rows **before** aggregation.
*   `HAVING` filters groups **after** aggregation.

Next, we will cover subqueries, which are queries nested inside other queries.
