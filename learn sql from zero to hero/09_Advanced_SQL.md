
# 09: Advanced SQL Concepts

In this final lesson, we will touch on some powerful, advanced features that can solve complex problems more efficiently: Common Table Expressions (CTEs), Window Functions, and Transactions.

---

## Common Table Expressions (CTEs)

A CTE allows you to define a temporary, named result set that you can reference within a `SELECT`, `INSERT`, `UPDATE`, or `DELETE` statement. CTEs help break down complex queries into simpler, more readable logical blocks.

A CTE is defined using the `WITH` keyword.

### Syntax

```sql
WITH CteName AS (
    -- The query that defines the CTE
    SELECT ...
)
-- The main query that uses the CTE
SELECT ...
FROM CteName;
```

**Example:** Let's use a CTE to get the total amount spent by each user, and then join it back to the `Users` table to get their names.

```sql
WITH UserSpending AS (
    SELECT
        UserID,
        SUM(Amount) AS TotalSpent,
        COUNT(OrderID) AS NumberOfOrders
    FROM Orders
    GROUP BY UserID
)
SELECT
    u.FirstName,
    us.TotalSpent,
    us.NumberOfOrders
FROM Users AS u
JOIN UserSpending AS us ON u.UserID = us.UserID
WHERE us.TotalSpent > 50;
```

This is often much cleaner than using a subquery in the `FROM` clause.

---

## Window Functions

Window functions perform a calculation across a set of table rows that are somehow related to the current row. Unlike aggregate functions, which collapse rows into a single output row, window functions return a value for **each** row.

They use the `OVER()` clause.

### Common Window Functions

*   **Ranking:** `ROW_NUMBER()`, `RANK()`, `DENSE_RANK()`
*   **Aggregate:** `SUM()`, `AVG()`, `COUNT()` used with `OVER()`
*   **Value:** `LAG()`, `LEAD()`

**Example:** Rank orders by amount for each user.

Let's imagine the `Orders` table has more data.

```sql
SELECT
    UserID,
    Amount,
    RANK() OVER (PARTITION BY UserID ORDER BY Amount DESC) as RankNum
FROM Orders;
```

*   `PARTITION BY UserID`: This is the "window". The calculation restarts for each user.
*   `ORDER BY Amount DESC`: The ranking is based on the order amount, from highest to lowest.

This query would return every order, but with an additional column `RankNum` showing its rank within that user's orders.

**Example (`LAG`):** Show the amount of the previous order for each user.

```sql
SELECT
    UserID,
    OrderDate,
    Amount,
    LAG(Amount, 1, 0) OVER (PARTITION BY UserID ORDER BY OrderDate) AS PreviousOrderAmount
FROM Orders;
```
`LAG(Amount, 1, 0)` looks back 1 row (`1`) within the current user's partition, ordered by date, and returns the `Amount`. If there is no previous row, it returns the default value `0`.

---

## Transactions

A transaction is a sequence of operations performed as a single logical unit of work. All of the operations in a transaction must succeed; otherwise, the entire transaction is rolled back, and the database is returned to the state it was in before the transaction began.

This ensures data integrity. The classic example is a bank transfer: you need to debit one account and credit another. If the credit fails after the debit succeeds, you have a serious problem. A transaction prevents this.

### Transaction Control Language (TCL)

*   `BEGIN TRANSACTION` (or `START TRANSACTION`): Marks the beginning of a transaction.
*   `COMMIT`: Saves all the changes made in the transaction to the database.
*   `ROLLBACK`: Undoes all the changes made in the transaction.

**Example:** Transfer $10 from User 1 to User 2. (Assuming we have a `BankAccounts` table).

```sql
BEGIN TRANSACTION;

-- 1. Debit User 1
UPDATE BankAccounts
SET Balance = Balance - 10
WHERE UserID = 1;

-- 2. Credit User 2
UPDATE BankAccounts
SET Balance = Balance + 10
WHERE UserID = 2;

-- Check for errors. If everything is okay, commit.
-- If there was an error, you would issue a ROLLBACK.

COMMIT;
```

This concludes the "SQL from Zero to Hero" series. With these concepts, you have a strong foundation to work with relational databases and tackle complex data challenges.
