
# Power Query Learning Datasets

This directory contains sample CSV files designed to help you learn and practice various Power Query operations. Each file presents opportunities for common data transformation, cleaning, and integration tasks.

## Datasets

### 1. `sales_data.csv`

**Description:** Contains sales records with quarterly breakdowns and regional information. This dataset is ideal for practicing unpivoting and aggregation.

**Columns:**
- `SaleID`: Unique identifier for each sale.
- `Date`: Date of the sale (YYYY-MM-DD).
- `Region`: Sales region (e.g., North, South, East, West).
- `ProductCategory`: Category of the product sold.
- `Q1_Sales`, `Q2_Sales`, `Q3_Sales`, `Q4_Sales`: Sales figures for each quarter.

**Suggested Power Query Operations:**
- **Unpivot Columns:** Transform `Q1_Sales` through `Q4_Sales` into two columns: `Quarter` and `SalesAmount`.
- **Change Data Types:** Ensure `Date` is a Date type, `SalesAmount` is Currency/Decimal Number.
- **Add Conditional Column:** Create a column `SalesPerformance` based on `SalesAmount` (e.g., "High" if > 5000, "Medium" if > 1000, "Low" otherwise).
- **Group By:** Aggregate `SalesAmount` by `Region` and `ProductCategory`.

### 2. `customers.csv`

**Description:** Contains basic customer information. Useful for merging with other tables and cleaning text data.

**Columns:**
- `CustomerID`: Unique identifier for each customer.
- `FirstName`: Customer's first name.
- `LastName`: Customer's last name.
- `Email`: Customer's email address.
- `Phone`: Customer's phone number.
- `Address`: Customer's full address.
- `JoinDate`: Date the customer joined (YYYY-MM-DD).

**Suggested Power Query Operations:**
- **Split Column:** Split `Address` into `Street`, `City`, `State`, `Zip Code` (requires careful parsing).
- **Clean Text:** Trim and clean `FirstName`, `LastName`, `Email` columns.
- **Change Data Types:** Ensure `JoinDate` is a Date type.
- **Add Custom Column:** Create a `FullName` column by combining `FirstName` and `LastName`.

### 3. `products.csv`

**Description:** Contains product details including category and stock levels. Good for practicing conditional logic and data type conversions.

**Columns:**
- `ProductID`: Unique identifier for each product.
- `ProductName`: Name of the product.
- `Category`: Product category.
- `UnitPrice`: Price per unit.
- `StockLevel`: Current quantity in stock.

**Suggested Power Query Operations:**
- **Change Data Types:** Ensure `UnitPrice` is Currency/Decimal Number, `StockLevel` is Whole Number.
- **Add Conditional Column:** Create a `StockStatus` column (e.g., "In Stock" if `StockLevel` > 0, "Out of Stock" if `StockLevel` = 0).
- **Filter Rows:** Filter to show only products with `StockLevel` below a certain threshold.
- **Merge Queries:** Merge with `sales_data.csv` (after unpivoting) on `ProductCategory` to analyze sales by product details.

### 4. `calendar.csv`

**Description:** A simple date dimension table, essential for time intelligence in data models. This table is ready to be loaded and used as a lookup table.

**Columns:**
- `Date`: Full date (YYYY-MM-DD).
- `Year`: Year of the date.
- `Month`: Month number (1-12).
- `MonthName`: Full name of the month (e.g., January).
- `Day`: Day of the month.
- `DayOfWeek`: Full name of the day of the week (e.g., Monday).
- `Quarter`: Quarter number (1-4).

**Suggested Power Query Operations:**
- **Set as Date Table:** Load this table and mark it as a Date Table in your data model (e.g., Power BI).
- **Merge Queries:** Merge with `sales_data.csv` on the `Date` column to enable time-based analysis.
- **Add Custom Column:** Create a `FiscalQuarter` if your fiscal year differs from the calendar year.

## General Power Query Practice

- **Merge Queries:** Combine `sales_data.csv` (after unpivoting) with `customers.csv` (on `CustomerID` if added to sales) or `products.csv` (on `ProductCategory`).
- **Append Queries:** If you had multiple `sales_data_regionX.csv` files, you could append them.
- **Error Handling:** Introduce errors into a column (e.g., text in a number column) and practice handling them.
- **Parameterization:** Create parameters for filtering data (e.g., a specific `Region` or `Year`).
