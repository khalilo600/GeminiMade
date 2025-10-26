
# 04: Joining Multiple Tables

Most real-world databases are normalized, meaning data is split into multiple related tables to reduce redundancy. `JOIN` clauses are used to combine rows from two or more tables based on a related column between them.

Let's assume we have a second table called `Orders`:

**`Orders` Table**
| OrderID | UserID (Foreign Key) | OrderDate  | Amount |
|---------|----------------------|------------|--------|
| 101     | 2                    | 2023-01-15 | 50.00  |
| 102     | 1                    | 2023-01-17 | 75.50  |
| 103     | 2                    | 2023-02-20 | 25.00  |

The `UserID` column in the `Orders` table is a **foreign key** that relates to the `UserID` (the primary key) in our `Users` table.

---

## `INNER JOIN`

The `INNER JOIN` keyword selects records that have matching values in both tables. It is the most common type of join.

### Syntax
```sql
SELECT columns
FROM table1
INNER JOIN table2
ON table1.related_column = table2.related_column;
```

**Example:** Get a list of users who have placed orders.

```sql
SELECT Users.FirstName, Users.LastName, Orders.OrderDate, Orders.Amount
FROM Users
INNER JOIN Orders ON Users.UserID = Orders.UserID;
```

**Result:**

| FirstName | LastName | OrderDate  | Amount |
|-----------|----------|------------|--------|
| Jane      | Smith    | 2023-01-15 | 50.00  |
| John      | Doe      | 2023-01-17 | 75.50  |
| Jane      | Smith    | 2023-02-20 | 25.00  |

*(Notice that Peter Jones is not in the result because he has no orders.)*

---

## `LEFT JOIN` (or `LEFT OUTER JOIN`)

The `LEFT JOIN` keyword returns all records from the left table (`table1`), and the matched records from the right table (`table2`). The result is `NULL` from the right side if there is no match.

**Example:** Get all users and any orders they might have.

```sql
SELECT Users.FirstName, Users.LastName, Orders.OrderDate, Orders.Amount
FROM Users
LEFT JOIN Orders ON Users.UserID = Orders.UserID;
```

**Result:**

| FirstName | LastName | OrderDate  | Amount |
|-----------|----------|------------|--------|
| John      | Doe      | 2023-01-17 | 75.50  |
| Jane      | Smith    | 2023-01-15 | 50.00  |
| Jane      | Smith    | 2023-02-20 | 25.00  |
| Peter     | Jones    | NULL       | NULL   |

*(This time, Peter Jones is included, but his order details are `NULL`.)*

---

## `RIGHT JOIN` (or `RIGHT OUTER JOIN`)

The `RIGHT JOIN` keyword returns all records from the right table (`table2`), and the matched records from the left table (`table1`). The result is `NULL` from the left side when there is no match.

It's less common than `LEFT JOIN`. You can usually rewrite a `RIGHT JOIN` as a `LEFT JOIN` by swapping the tables.

---

## `FULL OUTER JOIN`

The `FULL OUTER JOIN` keyword returns all records when there is a match in either the left or right table. It combines the functionality of both `LEFT JOIN` and `RIGHT JOIN`.

**Note:** MySQL does not support `FULL OUTER JOIN` directly, but it can be simulated using a `UNION` of `LEFT JOIN` and `RIGHT JOIN`.

**Example (in PostgreSQL or SQL Server):**

```sql
SELECT Users.FirstName, Orders.OrderID
FROM Users
FULL OUTER JOIN Orders ON Users.UserID = Orders.UserID;
```
This would return all users and all orders, matching them where possible and showing `NULL` where not.

---

## Using Table Aliases

When joining tables, queries can become long. You can use table aliases to make them shorter and more readable.

**Example:** The `INNER JOIN` from before, rewritten with aliases.

```sql
SELECT u.FirstName, u.LastName, o.OrderDate, o.Amount
FROM Users AS u
INNER JOIN Orders AS o ON u.UserID = o.UserID;
```

In the next lesson, we will cover how to insert, update, and delete data from your tables.
