
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

# --- Configuration ---
NUM_SALES_ROWS = 100000  # Number of sales records to generate
OUTPUT_CSV = "csv_data/sales.csv"
START_DATE = datetime(2022, 1, 1)
END_DATE = datetime(2023, 12, 31)

CUSTOMERS_CSV = "csv_data/customers.csv"
PRODUCTS_CSV = "csv_data/products.csv"

# --- Initialize Faker ---
fake = Faker()

# --- Load Dimension Data ---
print("Loading dimension data...")
try:
    customers_df = pd.read_csv(CUSTOMERS_CSV)
    customer_ids = customers_df['CustomerID'].tolist()
    if not customer_ids:
        print(f"Error: No CustomerIDs found in {CUSTOMERS_CSV}.")
        exit()

    products_df = pd.read_csv(PRODUCTS_CSV)
    product_ids = products_df['ProductID'].tolist()
    product_categories = products_df.set_index('ProductID')['Category'].to_dict()
    if not product_ids:
        print(f"Error: No ProductIDs found in {PRODUCTS_CSV}.")
        exit()

except FileNotFoundError as e:
    print(f"Error: Dimension file not found: {e}. Please ensure all dimension tables are generated first.")
    exit()

# --- Main Data Generation ---
def generate_sales_data(num_rows):
    """Generates a DataFrame of fake sales data with foreign keys."""
    print(f"Generating {num_rows} rows of sales data...")
    sales_data = []
    
    for i in range(num_rows):
        order_date = fake.date_time_between(start_date=START_DATE, end_date=END_DATE)
        customer_id = random.choice(customer_ids)
        product_id = random.choice(product_ids)
        quantity = random.randint(1, 5)
        
        # Determine price based on product category (from loaded products_df)
        category = product_categories.get(product_id, "Other") # Default to 'Other' if category not found
        if category == "Electronics":
            price = round(random.uniform(150.0, 2000.0), 2)
        elif category == "Books":
            price = round(random.uniform(10.0, 80.0), 2)
        elif category == "Home Goods":
            price = round(random.uniform(25.0, 400.0), 2)
        elif category == "Apparel":
            price = round(random.uniform(15.0, 250.0), 2)
        elif category == "Sports":
            price = round(random.uniform(20.0, 300.0), 2)
        elif category == "Groceries":
            price = round(random.uniform(1.0, 50.0), 2)
        else:
            price = round(random.uniform(5.0, 100.0), 2)
            
        total_price = round(quantity * price, 2)

        sales_data.append({
            "SaleID": 100000 + i,
            "OrderDate": order_date,
            "CustomerID": customer_id,
            "ProductID": product_id,
            "Quantity": quantity,
            "UnitPrice": price,
            "TotalPrice": total_price
        })
        
    return pd.DataFrame(sales_data)

# --- Script Execution ---
if __name__ == "__main__":
    df = generate_sales_data(NUM_SALES_ROWS)
    
    print(f"Saving sales data to {OUTPUT_CSV}...")
    df.to_csv(OUTPUT_CSV, index=False)
    
    print("---" * 10)
    print(f"Successfully generated {len(df)} rows of sales data in '{OUTPUT_CSV}'.")
    print("Here's a preview of the first 5 rows:")
    print(df.head())
    print("---" * 10)
