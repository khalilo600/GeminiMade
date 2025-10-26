## Text Functions: Manipulating and Formatting Text Data

Text functions in DAX are used to work with string values. They allow you to extract parts of text, change its case, find specific characters, replace text, and combine strings. These are often used in calculated columns to clean or prepare data for reporting.

Let's look at some common text functions:

### 1. Extracting Substrings

*   **`LEFT(<text>, <num_chars>)`**: Returns the specified number of characters from the beginning of a text string.
    *   **Example (Calculated Column):** `Product Code = LEFT(sales_data[Product], 3)`
        *   If `Product` is "Laptop", `Product Code` will be "Lap".

*   **`RIGHT(<text>, <num_chars>)`**: Returns the specified number of characters from the end of a text string.
    *   **Example (Calculated Column):** `Last 2 Chars = RIGHT(sales_data[Product], 2)`
        *   If `Product` is "Laptop", `Last 2 Chars` will be "op".

*   **`MID(<text>, <start_position>, <num_chars>)`**: Returns a specified number of characters from a text string, starting at the position you specify.
    *   **Example (Calculated Column):** `Middle Part = MID(sales_data[Product], 2, 3)`
        *   If `Product` is "Laptop", `Middle Part` will be "apt".

### 2. Length of Text

*   **`LEN(<text>)`**: Returns the number of characters in a text string.
    *   **Example (Calculated Column):** `Product Name Length = LEN(sales_data[Product])`
        *   If `Product` is "Laptop", `Product Name Length` will be 6.

### 3. Changing Case

*   **`UPPER(<text>)`**: Converts a text string to all uppercase letters.
    *   **Example (Calculated Column):** `Product Upper = UPPER(sales_data[Product])`
        *   If `Product` is "Laptop", `Product Upper` will be "LAPTOP".

*   **`LOWER(<text>)`**: Converts a text string to all lowercase letters.
    *   **Example (Calculated Column):** `Product Lower = LOWER(sales_data[Product])`
        *   If `Product` is "Laptop", `Product Lower` will be "laptop".

*   **`PROPER(<text>)`**: Converts the first letter of each word in a text string to uppercase and the remaining letters to lowercase.
    *   **Example (Calculated Column):** `Category Proper = PROPER(sales_data[Category])`
        *   If `Category` is "electronics", `Category Proper` will be "Electronics".

### 4. Finding and Replacing Text

*   **`FIND(<find_text>, <within_text>, [<start_num>], [<not_found_value>])`**: Returns the starting position of one text string within another text string. It is case-sensitive.
    *   **Example (Calculated Column):** `Position of 'o' = FIND("o", sales_data[Product])`
        *   If `Product` is "Laptop", `Position of 'o'` will be 4.

*   **`SEARCH(<find_text>, <within_text>, [<start_num>], [<not_found_value>])`**: Similar to `FIND`, but it is not case-sensitive.
    *   **Example (Calculated Column):** `Position of 'a' (case-insensitive) = SEARCH("a", sales_data[Product])`
        *   If `Product` is "Laptop", `Position of 'a' (case-insensitive)` will be 2.

*   **`REPLACE(<old_text>, <start_num>, <num_chars>, <new_text>)`**: Replaces part of a text string, based on the number of characters you specify.
    *   **Example (Calculated Column):** `Replaced Product = REPLACE(sales_data[Product], 1, 3, "XYZ")`
        *   If `Product` is "Laptop", `Replaced Product` will be "XYZtop".

*   **`SUBSTITUTE(<text>, <old_text>, <new_text>, [<instance_num>])`**: Replaces existing text with new text in a string. It's useful when you want to replace specific text, not just characters at a certain position.
    *   **Example (Calculated Column):** `Substituted Product = SUBSTITUTE(sales_data[Product], "top", "bottom")`
        *   If `Product` is "Laptop", `Substituted Product` will be "Labottom".

### 5. Combining Text

*   **`CONCATENATE(<text1>, <text2>)`**: Joins two text strings into one. You can only concatenate two strings at a time. The `&` operator is generally preferred for combining multiple strings.
    *   **Example (Calculated Column):** `Full Order ID = CONCATENATE("Order-", sales_data[OrderID])`
        *   If `OrderID` is 1, `Full Order ID` will be "Order-1".

*   **`CONCATENATEX(<table_name>, <expression>, [<delimiter>], [<order_by_expression>], [<order>])`**: Concatenates the result of an expression evaluated for each row in a table. This is an iterator function and is very powerful for creating lists of items.
    *   **Example (Measure - requires a visual context like Product):**
        ```dax
        Products Sold in Order = CONCATENATEX(
            FILTER(sales_data, sales_data[OrderID] = MAX(sales_data[OrderID])),
            sales_data[Product],
            ", "
        )
        ```
        *   This measure would list all products within a given order, separated by a comma.

### 6. Cleaning Text

*   **`TRIM(<text>)`**: Removes all spaces from a text string except for single spaces between words.
    *   **Example (Calculated Column):** `Cleaned Product = TRIM("  Laptop  ")`
        *   `Cleaned Product` will be "Laptop".

These text functions provide robust capabilities for data preparation and presentation within your Power BI models.