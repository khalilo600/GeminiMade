
import pandas as pd

# --- Configuration ---
SALES_CSV = "csv_data/sales.csv"
PRODUCTS_CSV = "csv_data/products.csv"
CUSTOMERS_CSV = "csv_data/customers.csv"
GEOGRAPHY_CSV = "csv_data/geography.csv"

def analyze_data():
    """Performs basic analysis on the generated sales data."""
    print("Performing basic data analysis...")
    
    try:
        sales_df = pd.read_csv(SALES_CSV)
        products_df = pd.read_csv(PRODUCTS_CSV)
        customers_df = pd.read_csv(CUSTOMERS_CSV)
        geography_df = pd.read_csv(GEOGRAPHY_CSV)

        # Merge sales with products to get product categories
        sales_products_df = pd.merge(sales_df, products_df, on='ProductID', how='left')

        # Merge customers with geography to get country information
        customers_geo_df = pd.merge(customers_df, geography_df, on='GeographyID', how='left')

        # Merge sales_products with customers_geo to get full context
        full_df = pd.merge(sales_products_df, customers_geo_df, on='CustomerID', how='left')

        # Analysis 1: Total Sales by Product Category
        sales_by_category = full_df.groupby('Category')['TotalPrice'].sum().sort_values(ascending=False)
        print("\n--- Total Sales by Product Category ---")
        print(sales_by_category.head())

        # Analysis 2: Number of Customers by Country
        customers_by_country = customers_geo_df.groupby('Country')['CustomerID'].count().sort_values(ascending=False)
        print("\n--- Number of Customers by Country (Top 10) ---")
        print(customers_by_country.head(10))

        # Analysis 3: Average Order Value
        avg_order_value = full_df['TotalPrice'].mean()
        print(f"\n--- Average Order Value: ${avg_order_value:.2f} ---")

    except FileNotFoundError as e:
        print(f"Error: Required CSV file not found: {e}")
    except Exception as e:
        print(f"An error occurred during analysis: {e}")

if __name__ == "__main__":
    analyze_data()
