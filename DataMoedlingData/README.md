# Power BI Data Modeling Project

This project provides a set of synthetic data and DAX examples to help you practice and understand Power BI data modeling concepts.

## Project Structure

- `generate_data.py`: Python script to generate synthetic sales, product, customer, and date data.
- `connections.py`: Python script demonstrating how to load the generated CSVs into pandas DataFrames.
- `requirements.txt`: Lists Python dependencies for this project.
- `*.csv`: Generated data files (Customers.csv, Dates.csv, Products.csv, Sales.csv).
- `dax_*.txt`: Text files containing DAX function examples and explanations for various categories (Text, Math, Date, Finance, CALCULATE, Row Context).

## Setup Instructions

1.  **Clone this repository** (if applicable) or ensure all project files are in a single directory.

2.  **Install Python Dependencies:**
    It's recommended to use a virtual environment.
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
    pip install -r requirements.txt
    ```

## Generating Data

To generate the synthetic data, run the `generate_data.py` script:

```bash
python3 generate_data.py
```

This will create the following CSV files in your project directory:
- `Customers.csv`
- `Dates.csv`
- `Products.csv`
- `Sales.csv`

## Using `connections.py`

The `connections.py` script demonstrates how you can load the generated CSV data into pandas DataFrames using Python. This is useful if you plan to do further data manipulation or analysis using Python.

To run it:

```bash
python3 connections.py
```

## Importing Data into Power BI and Establishing Relationships

Follow these steps to create your data model in Power BI Desktop:

1.  **Open Power BI Desktop.**

2.  **Get Data:**
    *   Click on "Get data" from the Home tab.
    *   Select "Text/CSV" and click "Connect".
    *   Navigate to your project directory and select `Customers.csv`. Click "Open".
    *   In the preview window, ensure the data looks correct and click "Load".
    *   Repeat this process for `Dates.csv`, `Products.csv`, and `Sales.csv`.

3.  **Navigate to Model View:**
    *   Once all four CSVs are loaded, click on the "Model" icon on the left-hand side of Power BI Desktop (it looks like three interconnected tables).

4.  **Create Relationships:**
    *   Power BI might automatically detect some relationships. Review them to ensure they are correct.
    *   If relationships are missing or incorrect, drag and drop the primary key from a dimension table to the corresponding foreign key in the fact table:
        *   **`Products` to `Sales`:** Drag `ProductID` from `Products` to `ProductID` in `Sales`.
        *   **`Customers` to `Sales`:** Drag `CustomerID` from `Customers` to `CustomerID` in `Sales`.
        *   **`Dates` to `Sales`:** Drag `DateID` from `Dates` to `DateID` in `Sales`.
    *   Ensure the cardinality is correct (usually "One to Many" from dimension to fact table).

## DAX Examples

Explore the `dax_*.txt` files for examples of various DAX functions and concepts:

- `dax_text_functions.txt`: Examples for manipulating text strings.
- `dax_math_functions.txt`: Examples for numerical aggregations and calculations.
- `dax_date_functions.txt`: Examples for time-based analysis and time intelligence.
- `dax_finance_functions.txt`: Examples for common financial metrics.
- `dax_calculate_function.txt`: Explanations and examples of the powerful `CALCULATE` function.
- `dax_row_context.txt`: Explanations and examples of row context and its interaction with filter context.

These examples are designed to be used as a reference when building your own measures and calculated columns in Power BI.

## Data Model Overview

The generated data follows a star schema, which is a recommended practice for Power BI data modeling:

-   **Fact Table:** `Sales` (contains transactional data, foreign keys to dimensions)
-   **Dimension Tables:**
    -   `Products` (details about each product)
    -   `Customers` (details about each customer)
    -   `Dates` (details about each date)

## Further Enhancements

Consider adding a `.gitignore` file if you plan to use version control, to exclude generated CSVs, virtual environments, and other non-essential files from your repository.
