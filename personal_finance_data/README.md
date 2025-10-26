
# Personal Finance Tracker Database Schema

This document outlines the schema for a Personal Finance Tracker database. This database is designed to help track income, expenses, budgets, and savings goals.

## Tables

The database consists of the following tables:

- **Accounts**: Stores information about bank accounts, credit cards, etc.
- **Categories**: Categorizes transactions (e.g., Food, Rent, Salary).
- **Transactions**: Records all income and expenses.
- **Budgets**: Sets and tracks budgets for different categories.
- **Goals**: Tracks financial goals (e.g., saving for a down payment).

### Accounts

| Field       | Type     | Description              |
|-------------|----------|--------------------------|
| AccountID   | Integer  | Primary Key              |
| AccountName | Text     | Name of the account      |
| AccountType | Text     | Type of account (e.g., Checking, Savings, Credit Card) |
| Balance     | Currency | Current balance of the account |
| Currency    | Text     | Currency of the account (e.g., USD, EUR) |

### Categories

| Field        | Type    | Description              |
|--------------|---------|--------------------------|
| CategoryID   | Integer | Primary Key              |
| CategoryName | Text    | Name of the category     |

### Transactions

| Field           | Type     | Description              |
|-----------------|----------|--------------------------|
| TransactionID   | Integer  | Primary Key              |
| AccountID       | Integer  | Foreign Key to `Accounts`|
| CategoryID      | Integer  | Foreign Key to `Categories`|
| TransactionDate | Date     | Date of the transaction  |
| Amount          | Currency | Amount of the transaction|
| TransactionType | Text     | Type of transaction (e.g., Income, Expense) |
| Description     | Text     | Description of the transaction |

### Budgets

| Field        | Type     | Description              |
|--------------|----------|--------------------------|
| BudgetID     | Integer  | Primary Key              |
| CategoryID   | Integer  | Foreign Key to `Categories`|
| Month        | Integer  | Month for the budget (1-12) |
| Year         | Integer  | Year for the budget      |
| BudgetAmount | Currency | Budgeted amount for the category |

### Goals

| Field         | Type     | Description              |
|---------------|----------|--------------------------|
| GoalID        | Integer  | Primary Key              |
| GoalName      | Text     | Name of the financial goal |
| TargetAmount  | Currency | Target amount for the goal |
| CurrentAmount | Currency | Current amount saved towards the goal |
| TargetDate    | Date     | Target date to achieve the goal |
| Status        | Text     | Status of the goal (e.g., In Progress, Achieved, Cancelled) |

## Relationships

- **Accounts** and **Transactions**: One-to-Many.
- **Categories** and **Transactions**: One-to-Many.
- **Categories** and **Budgets**: One-to-Many.

## Queries

- **Account Balance**: Get the current balance for each account.
- **Transactions by Category**: List all transactions for a specific category over a period.
- **Monthly Spending**: Summarize total spending per category for a given month.
- **Budget vs. Actual**: Compare budgeted amounts against actual spending for each category.
- **Goal Progress**: Track the progress of each financial goal.

## Reports

- **Monthly Income/Expense Report**: A detailed report of all income and expenses for a given month, grouped by category.
- **Budget Performance Report**: A report comparing budgeted amounts to actual spending, highlighting over/under spending.
- **Net Worth Statement**: A report summarizing all account balances to show overall net worth.
- **Financial Goal Progress Report**: A report detailing the progress towards each financial goal, including remaining amount and time.
