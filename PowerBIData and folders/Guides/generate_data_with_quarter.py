
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

# --- Configuration ---
NUM_ROWS = 100000  # Number of sales records to generate
OUTPUT_CSV = "salesWithDatesAndQuarter.csv"
START_DATE = datetime(2022, 1, 1)
END_DATE = datetime(2023, 12, 31)

# --- Initialize Faker ---
fake = Faker()

# --- Pre-generate realistic-looking data pools ---
print("Generating data pools...")
num_unique_customers = NUM_ROWS // 20
customers = [{"name": fake.name(), "country": fake.country()} for _ in range(num_unique_customers)]

products = {
    "Electronics": ["Laptop", "Smartphone", "Tablet", "Headphones", "Monitor", "Camera"],
    "Books": ["Science Fiction Novel", "History Book", "Cookbook", "Biography", "Fantasy Novel"],
    "Home Goods": ["Coffee Maker", "Blender", "Toaster", "Vacuum Cleaner", "Dinnerware Set"],
    "Apparel": ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Dress Shirt"],
    "Sports": ["Basketball", "Yoga Mat", "Dumbbells", "Running Shoes", "Tent"]
}
product_list = [(cat, prod) for cat, prods in products.items() for prod in prods]

# --- Main Data Generation ---
def generate_data(num_rows):
    """Generates a DataFrame of fake sales data."""
    print(f"Generating {num_rows} rows of data...")
    data = []
    
    for i in range(num_rows):
        # Choose customer
        customer = random.choice(customers)
        
        # Choose product and category
        category, product_name = random.choice(product_list)
        
        # Generate other attributes
        order_date = fake.date_time_between(start_date=START_DATE, end_date=END_DATE)
        quantity = random.randint(1, 5)
        
        # Price based on category
        if category == "Electronics":
            price = round(random.uniform(150.0, 2000.0), 2)
        elif category == "Books":
            price = round(random.uniform(10.0, 80.0), 2)
        elif category == "Home Goods":
            price = round(random.uniform(25.0, 400.0), 2)
        else:
            price = round(random.uniform(15.0, 250.0), 2)
            
        total_price = round(quantity * price, 2)

        data.append({
            "OrderID": 1000 + i,
            "OrderDate": order_date,
            "CustomerName": customer["name"],
            "Country": customer["country"],
            "Category": category,
            "Product": product_name,
            "Quantity": quantity,
            "Price": price,
            "TotalPrice": total_price
        })
        
    return pd.DataFrame(data)

# --- Script Execution ---
if __name__ == "__main__":
    df = generate_data(NUM_ROWS)
    
    # Add Quarter column
    df['OrderDate'] = pd.to_datetime(df['OrderDate'])
    df['Quarter'] = df['OrderDate'].dt.to_period('Q').astype(str)

    print(f"Saving data to {OUTPUT_CSV}...")
    df.to_csv(OUTPUT_CSV, index=False)
    
    print("---" * 10)
    print(f"Successfully generated {len(df)} rows of data in '{OUTPUT_CSV}'.")
    print("Here's a preview of the first 5 rows:")
    print(df.head())
    print("---" * 10)

