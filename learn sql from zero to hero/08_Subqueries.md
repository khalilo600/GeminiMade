
# 08: Subqueries (Nested Queries)

A subquery, also known as an inner query or nested query, is a query within another SQL query. Subqueries can be used in various places, including the `SELECT`, `FROM`, `WHERE`, and `HAVING` clauses.

---

## Subqueries in the `WHERE` Clause

This is the most common use case. You can use a subquery to return a single value or a list of values to be used in the `WHERE` condition of the outer query.

**Example:** Find all orders placed by a specific user, 'John Doe'.

First, we need to find the `UserID` for John Doe. We can do this with a subquery.

```sql
SELECT UserID FROM Users WHERE FirstName = 'John' AND LastName = 'Doe'
```

This query returns `1`. Now we can use this result to find all orders by that user.

```sql
SELECT *
FROM Orders
WHERE UserID = (SELECT UserID FROM Users WHERE FirstName = 'John' AND LastName = 'Doe');
```

**Result:**

| OrderID | UserID | Amount |
|---------|--------|--------|
| 102     | 1      | 75.50  |


### Using `IN` with Subqueries

If the subquery returns multiple rows, you can use the `IN` operator.

**Example:** Find all orders from users named 'Jane' or 'Peter'.

```sql
SELECT *
FROM Orders
WHERE UserID IN (SELECT UserID FROM Users WHERE FirstName IN ('Jane', 'Peter'));
```

---

## Subqueries in the `FROM` Clause

When a subquery is used in the `FROM` clause, it creates a temporary table (also called a derived table) that the outer query can then select from. The subquery must be given an alias.

**Example:** Calculate the average amount of all orders placed by each user, and then find the maximum average amount among all users.

1.  **Inner Query:** First, find the average amount per user.
    ```sql
    SELECT UserID, AVG(Amount) as AvgOrderAmount
    FROM Orders
    GROUP BY UserID
    ```

2.  **Outer Query:** Now, treat that result as a table and find the maximum average.
    ```sql
    SELECT MAX(AvgOrderAmount)
    FROM (
        SELECT UserID, AVG(Amount) as AvgOrderAmount
        FROM Orders
        GROUP BY UserID
    ) AS UserAverages; -- The alias is required
    ```

---

## Correlated Subqueries

A correlated subquery is a subquery that depends on the outer query for its values. The subquery is executed once for every row processed by the outer query.

Correlated subqueries can be slow, and it's often possible to rewrite them using `JOIN`s for better performance.

**Example:** Find all users who have placed at least one order. (This is inefficient, a `JOIN` is better, but it demonstrates the concept).

```sql
SELECT FirstName, LastName
FROM Users u
WHERE EXISTS (
    SELECT 1
    FROM Orders o
    WHERE o.UserID = u.UserID -- The subquery is correlated with the outer query via the alias 'u'
);
```

The `EXISTS` operator returns `TRUE` if the subquery returns one or more rows.

---

## Subqueries in the `SELECT` Clause

A subquery can also be used in the `SELECT` list. This is often a correlated subquery that returns a single value (a scalar value).

**Example:** Show each user and a count of how many orders they have placed.

```sql
SELECT
    u.FirstName,
    u.LastName,
    (SELECT COUNT(*) FROM Orders o WHERE o.UserID = u.UserID) AS NumberOfOrders
FROM Users u;
```

**Result:**

| FirstName | LastName | NumberOfOrders |
|-----------|----------|----------------|
| John      | Doe      | 1              |
| Jane      | Smith    | 2              |
| Peter     | Jones    | 0              |

While this works, it can often be rewritten as a `JOIN` with `GROUP BY`, which is usually more efficient.

Next, we will explore more advanced SQL concepts like Window Functions and Common Table Expressions (CTEs).
