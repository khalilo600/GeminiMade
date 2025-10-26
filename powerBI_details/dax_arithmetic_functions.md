## Arithmetic Functions: Performing Numerical Calculations

Arithmetic functions in DAX are used to perform mathematical operations on numerical values. While basic arithmetic operators (`+`, `-`, `*`, `/`) are commonly used, DAX also provides built-in functions for more specific or robust numerical calculations.

### 1. Basic Aggregation Functions

These are some of the most frequently used functions for summarizing data.

*   **`SUM(<column>)`**: Adds all the numbers in a column.
    *   **Example (Measure):** `Total Quantity Sold = SUM(sales_data[Quantity])`

*   **`AVERAGE(<column>)`**: Calculates the arithmetic mean of the numbers in a column.
    *   **Example (Measure):** `Average Price = AVERAGE(sales_data[Price])`

*   **`MIN(<column>)`**: Returns the smallest number in a column.
    *   **Example (Measure):** `Lowest Sale = MIN(sales_data[Total Sale])`

*   **`MAX(<column>)`**: Returns the largest number in a column.
    *   **Example (Measure):** `Highest Sale = MAX(sales_data[Total Sale])`

*   **`COUNT(<column>)`**: Counts the number of non-blank cells in a column.
    *   **Example (Measure):** `Number of Products = COUNT(sales_data[Product])`

*   **`COUNTROWS(<table>)`**: Counts the number of rows in the specified table.
    *   **Example (Measure):** `Total Orders = COUNTROWS(sales_data)`

### 2. Division Function

*   **`DIVIDE(<numerator>, <denominator>, [<alternateresult>])`**: Performs division and allows you to specify an alternate result for division by zero cases, preventing errors. It's highly recommended over the `/` operator for robustness.
    *   **Example (Measure):** `Profit Margin = DIVIDE([Total Profit], [Total Revenue], 0)`
        *   If `[Total Revenue]` is 0, it will return 0 instead of an error.

### 3. Rounding Functions

*   **`ROUND(<value>, <num_digits>)`**: Rounds a number to the specified number of digits.
    *   **Example (Calculated Column):** `Rounded Price = ROUND(sales_data[Price], 2)`

*   **`ROUNDUP(<value>, <num_digits>)`**: Rounds a number up, away from zero.
    *   **Example (Calculated Column):** `Price Rounded Up = ROUNDUP(sales_data[Price], 0)`

*   **`ROUNDDOWN(<value>, <num_digits>)`**: Rounds a number down, towards zero.
    *   **Example (Calculated Column):** `Price Rounded Down = ROUNDDOWN(sales_data[Price], 0)`

*   **`INT(<value>)`**: Truncates a number to an integer by removing the decimal, without rounding.
    *   **Example (Calculated Column):** `Integer Quantity = INT(sales_data[Quantity])`

### 4. Sign and Absolute Value

*   **`ABS(<number>)`**: Returns the absolute value of a number (the number without its sign).
    *   **Example (Calculated Column):** `Absolute Difference = ABS([Sales Target] - [Actual Sales])`

*   **`SIGN(<number>)`**: Returns the sign of a number: 1 if positive, -1 if negative, and 0 if zero.
    *   **Example (Calculated Column):** `Sales Trend = SIGN([Current Sales] - [Previous Sales])`

### 5. Power and Square Root

*   **`POWER(<number>, <power>)`**: Returns the result of a number raised to a power.
    *   **Example (Calculated Column):** `Volume Squared = POWER(sales_data[Volume], 2)`

*   **`SQRT(<number>)`**: Returns the square root of a number.
    *   **Example (Calculated Column):** `Distance = SQRT([X_Coord]^2 + [Y_Coord]^2)`

These arithmetic functions, combined with operators, provide a comprehensive toolkit for all your numerical data manipulation and aggregation needs in Power BI.