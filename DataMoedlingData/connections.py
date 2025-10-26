import pandas as pd

def load_data():
    """Loads the generated CSV files into pandas DataFrames."""
    try:
        customers_df = pd.read_csv("Customers.csv")
        dates_df = pd.read_csv("Dates.csv")
        products_df = pd.read_csv("Products.csv")
        sales_df = pd.read_csv("Sales.csv")

        print("Data loaded successfully into pandas DataFrames:")
        print("Customers (first 5 rows):")
        print(customers_df.head())
        print("\nDates (first 5 rows):")
        print(dates_df.head())
        print("\nProducts (first 5 rows):")
        print(products_df.head())
        print("\nSales (first 5 rows):")
        print(sales_df.head())

        return customers_df, dates_df, products_df, sales_df
    except FileNotFoundError as e:
        print(f"Error loading file: {e}. Make sure the CSV files are in the same directory as this script.")
        return None, None, None, None

if __name__ == "__main__":
    customers, dates, products, sales = load_data()

