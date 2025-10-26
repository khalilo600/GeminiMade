# Core Dimensions and Sales Data

This folder contains the foundational dimension tables and the primary sales fact table for the BI model.

## Files:

### `calendar.csv`
*   **Description:** A time dimension table.
*   **Columns:**
    *   `Date`: Unique date (Primary Key)
    *   `Year`: Year of the date
    *   `Quarter`: Quarter of the year (1-4)
    *   `Month`: Month number (1-12)
    *   `MonthName`: Full name of the month
    *   `Day`: Day of the month
    *   `DayOfWeek`: Day of the week (0=Monday, 6=Sunday)
    *   `DayName`: Full name of the day
    *   `IsWeekend`: Boolean indicating if the day is a weekend

### `geography.csv`
*   **Description:** A geographical dimension table.
*   **Columns:**
    *   `GeographyID`: Unique identifier for a geographical location (Primary Key)
    *   `City`: City name
    *   `State`: State/Province name
    *   `Country`: Country name

### `products.csv`
*   **Description:** A product dimension table.
*   **Columns:**
    *   `ProductID`: Unique identifier for a product (Primary Key)
    *   `ProductName`: Name of the product
    *   `Category`: Product category
    *   `Supplier`: Supplier of the product

### `customers.csv`
*   **Description:** A customer dimension table.
*   **Columns:**
    *   `CustomerID`: Unique identifier for a customer (Primary Key)
    *   `CustomerName`: Name of the customer
    *   `Email`: Customer's email address
    *   `CustomerSegment`: Segment the customer belongs to (e.g., Retail, VIP)
    *   `GeographyID`: Foreign Key linking to `geography.csv`

### `sales.csv`
*   **Description:** The main sales transaction fact table.
*   **Columns:**
    *   `SaleID`: Unique identifier for a sale (Primary Key)
    *   `OrderDate`: Date and time of the order (Foreign Key linking to `calendar.csv`'s `Date`)
    *   `CustomerID`: Foreign Key linking to `customers.csv`
    *   `ProductID`: Foreign Key linking to `products.csv`
    *   `Quantity`: Quantity of items sold
    *   `UnitPrice`: Price per unit at the time of sale
    *   `TotalPrice`: Total price of the sale (`Quantity` * `UnitPrice`)

### `returns.csv`
*   **Description:** A fact table tracking product returns.
*   **Columns:**
    *   `ReturnID`: Unique identifier for a return (Primary Key)
    *   `SaleID`: Foreign Key linking to the original sale in `sales.csv`
    *   `ReturnDate`: Date of the return (Foreign Key linking to `calendar.csv`'s `Date`)
    *   `CustomerID`: Foreign Key linking to `customers.csv`
    *   `ProductID`: Foreign Key linking to `products.csv`
    *   `ReturnQuantity`: Quantity of items returned
    *   `ReturnReason`: Reason for the return
    *   `RefundAmount`: Amount refunded for the return
