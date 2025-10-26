# Learning Guide: Power BI with Generated Data

This guide will walk you through the process of importing the generated CSV datasets into Power BI, setting up relationships, and performing basic analysis. We'll use the **Sales/E-commerce** dataset as our primary example.

## Step 1: Get Power BI Desktop

If you don't already have it, download and install Power BI Desktop from the official Microsoft website.

## Step 2: Import Your Data

1.  **Open Power BI Desktop.**
2.  On the "Home" tab, click **"Get data"**.
3.  Select **"Text/CSV"** from the common data sources.
4.  Navigate to your project directory and then into the `csv_data` folder.
5.  Select `calendar.csv` and click "Open".
6.  In the preview window, ensure the data looks correct (Power BI usually detects headers and data types automatically). Click **"Load"**.
7.  Repeat steps 2-6 for all the CSV files in the `csv_data` folder:
    *   `customers.csv`
    *   `geography.csv`
    *   `products.csv`
    *   `sales.csv`
    *   `returns.csv`
8.  **Optional (for other domains):** Repeat the process for files in `public_health_data`, `social_stats_data`, `environmental_data`, and `financial_markets_data` when you're ready to explore those.

## Step 3: Set Up Relationships (Build Your Star Schema)

This is a crucial step to connect your tables and enable meaningful analysis.

1.  Go to the **"Model" view** (the icon with three tables connected by lines on the left sidebar).
2.  Power BI might automatically detect some relationships. Review them carefully.
3.  **Create/Verify the following relationships for the Sales/E-commerce model:**
    *   Drag `CustomerID` from `sales` to `CustomerID` in `customers` (Many-to-One).
    *   Drag `ProductID` from `sales` to `ProductID` in `products` (Many-to-One).
    *   Drag `GeographyID` from `customers` to `GeographyID` in `geography` (Many-to-One).
    *   Drag `OrderDate` from `sales` to `Date` in `calendar` (Many-to-One).
        *   *Note:* Ensure `OrderDate` in `sales` is treated as a date. You might need to create a new column in `sales` that extracts just the date part if `OrderDate` includes time and you want to link it to the `Date` column in `calendar` which is typically just a date.
    *   Drag `SaleID` from `returns` to `SaleID` in `sales` (Many-to-One).
    *   Drag `CustomerID` from `returns` to `CustomerID` in `customers` (Many-to-One).
    *   Drag `ProductID` from `returns` to `ProductID` in `products` (Many-to-One).
    *   Drag `ReturnDate` from `returns` to `Date` in `calendar` (Many-to-One).

## Step 4: Basic Analysis and Visualizations (Sales Example)

1.  Go to the **"Report" view** (the icon with a bar chart on the left sidebar).
2.  **Total Sales by Product Category:**
    *   From the "Fields" pane, expand `products` and drag `Category` to the report canvas.
    *   Expand `sales` and drag `TotalPrice` to the same visual. Power BI will likely create a bar chart showing total sales per category.
3.  **Sales Trend Over Time:**
    *   From the "Fields" pane, expand `calendar` and drag `Year` and `MonthName` to the report canvas.
    *   Expand `sales` and drag `TotalPrice` to the same visual. This can show monthly or yearly sales trends.
4.  **Sales by Country:**
    *   From the "Fields" pane, expand `geography` and drag `Country` to the report canvas.
    *   Expand `sales` and drag `TotalPrice` to the same visual.
5.  **Customer Count by Segment:**
    *   From the "Fields" pane, expand `customers` and drag `CustomerSegment` to the report canvas.
    *   Drag `CustomerID` to the same visual. Change the aggregation for `CustomerID` to "Count (Distinct)".

## Step 5: Explore Other Datasets

Once you're comfortable with the Sales data, you can apply the same principles to the other datasets:

*   **Public Health:** Import `public_health_data/diseases.csv`, `public_health_data/persons.csv`, `public_health_data/health_records.csv`. Link `PersonID`, `DiseaseID`, and `Date` to their respective dimensions.
*   **Social Statistics:** Import `social_stats_data/schools.csv`, `social_stats_data/companies.csv`, `social_stats_data/enrollment.csv`, `social_stats_data/employment_records.csv`. Link `PersonID`, `SchoolID`, `CompanyID`, and `Date`.
*   **Environmental Data:** Import `environmental_data/sensors.csv`, `environmental_data/air_quality_readings.csv`. Link `SensorID` and `Date`.
*   **Financial Markets:** Import `financial_markets_data/stocks.csv`, `financial_markets_data/daily_stock_prices.csv`. Link `StockID` and `Date`.

Remember to always set up your relationships correctly in the "Model" view before attempting to create visuals.

Happy analyzing!