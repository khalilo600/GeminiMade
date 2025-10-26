## Date and Time Functions: Working with Temporal Data

Date and Time functions in DAX are crucial for performing calculations and analyses based on dates and times. They allow you to extract parts of dates, create new dates, and perform calculations across different time periods. These functions are often used in conjunction with a dedicated Date Table for robust time intelligence.

### 1. Date and Time Creation

*   **`DATE(<year>, <month>, <day>)`**: Returns a date in datetime format.
    *   **Example (Calculated Column):** `Order Date New = DATE(2023, 1, 15)`

*   **`TIME(<hour>, <minute>, <second>)`**: Returns a time in datetime format.
    *   **Example (Calculated Column):** `Order Time New = TIME(14, 30, 0)`

*   **`DATETIME(<date>, <time>)`**: Combines a date and time into a single datetime value.
    *   **Example (Calculated Column):** `Order DateTime = DATETIME(sales_data[Order Date], sales_data[Order Time])`

*   **`TODAY()`**: Returns the current date.
    *   **Example (Measure):** `Current Date = TODAY()`

*   **`NOW()`**: Returns the current date and time.
    *   **Example (Measure):** `Current DateTime = NOW()`

### 2. Date and Time Part Extraction

*   **`YEAR(<date>)`**: Returns the year of a given date.
    *   **Example (Calculated Column):** `Order Year = YEAR(sales_data[OrderDate])`

*   **`MONTH(<date>)`**: Returns the month number (1-12) of a given date.
    *   **Example (Calculated Column):** `Order Month Number = MONTH(sales_data[OrderDate])`

*   **`DAY(<date>)`**: Returns the day of the month (1-31) of a given date.
    *   **Example (Calculated Column):** `Order Day = DAY(sales_data[OrderDate])`

*   **`HOUR(<datetime>)`**: Returns the hour (0-23) of a given datetime.
    *   **Example (Calculated Column):** `Order Hour = HOUR(sales_data[OrderDateTime])`

*   **`MINUTE(<datetime>)`**: Returns the minute (0-59) of a given datetime.
    *   **Example (Calculated Column):** `Order Minute = MINUTE(sales_data[OrderDateTime])`

*   **`SECOND(<datetime>)`**: Returns the second (0-59) of a given datetime.
    *   **Example (Calculated Column):** `Order Second = SECOND(sales_data[OrderDateTime])`

*   **`WEEKDAY(<date>, [<return_type>])`**: Returns a number representing the day of the week (1-7 or 0-6 depending on `return_type`).
    *   **Example (Calculated Column):** `Order Weekday = WEEKDAY(sales_data[OrderDate], 2)` (Returns 1 for Monday, 7 for Sunday)

*   **`WEEKNUM(<date>, [<return_type>])`**: Returns the week number of the year for a given date.
    *   **Example (Calculated Column):** `Order Week Number = WEEKNUM(sales_data[OrderDate], 21)`

### 3. Date Calculations

*   **`DATEDIFF(<start_date>, <end_date>, <interval>)`**: Returns the count of the specified datepart boundaries crossed between two dates.
    *   **Example (Calculated Column):** `Days to Ship = DATEDIFF(sales_data[OrderDate], sales_data[ShipDate], DAY)`

*   **`EDATE(<start_date>, <months>)`**: Returns the date that is the indicated number of months before or after the start date.
    *   **Example (Calculated Column):** `Due Date = EDATE(sales_data[OrderDate], 1)` (Adds one month to the order date)

*   **`EOMONTH(<start_date>, <months>)`**: Returns the date for the last day of the month that is the indicated number of months before or after the start date.
    *   **Example (Calculated Column):** `End of Next Month = EOMONTH(sales_data[OrderDate], 1)`

### 4. Time Intelligence (Requires a Date Table)

These functions are typically used within `CALCULATE` and require a properly marked Date Table.

*   **`TOTALYTD(<expression>, <dates>, [<filter>], [<year_end_date>])`**: Calculates the year-to-date total.
    *   **Example (Measure):** `Total Sales YTD = TOTALYTD([Total Revenue], 'Date'[Date])`

*   **`SAMEPERIODLASTYEAR(<dates>)`**: Returns a set of dates in the same period as the previous year.
    *   **Example (Measure):** `Sales Last Year = CALCULATE([Total Revenue], SAMEPERIODLASTYEAR('Date'[Date]))`

*   **`DATEADD(<dates>, <number_of_intervals>, <interval>)`**: Returns a table that contains a column of dates, shifted either forward or backward in time by the specified number of intervals.
    *   **Example (Measure):** `Sales Previous Month = CALCULATE([Total Revenue], DATEADD('Date'[Date], -1, MONTH))`

*   **`DATESBETWEEN(<dates>, <start_date>, <end_date>)`**: Returns a table that contains a column of dates that begins with the start date and continues until the end date.
    *   **Example (Measure):** `Sales Last 7 Days = CALCULATE([Total Revenue], DATESBETWEEN('Date'[Date], MAX('Date'[Date]) - 6, MAX('Date'[Date])))`

Mastering these date and time functions is essential for building powerful time-based analyses and reports in Power BI.