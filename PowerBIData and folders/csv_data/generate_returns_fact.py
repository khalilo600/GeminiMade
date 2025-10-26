
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

# --- Configuration ---
SALES_CSV = "csv_data/sales.csv"
OUTPUT_CSV = "csv_data/returns.csv"
RETURN_RATE = 0.10  # 10% of sales will have a return

fake = Faker()

def generate_returns_data():
    """Generates a DataFrame of fake returns data."""
    print("Generating returns data...")
    
    try:
        sales_df = pd.read_csv(SALES_CSV)
        # Ensure OrderDate is datetime for comparison
        sales_df['OrderDate'] = pd.to_datetime(sales_df['OrderDate'])
    except FileNotFoundError:
        print(f"Error: {SALES_CSV} not found. Please generate the sales fact table first.")
        return

    # Select a subset of sales to have returns
    num_returns = int(len(sales_df) * RETURN_RATE)
    returns_sales = sales_df.sample(n=num_returns, random_state=42).copy()

    returns_data = []
    return_reasons = [
        "Damaged Product", "Wrong Item Shipped", "Customer Changed Mind",
        "Product Not as Described", "Defective Product", "Wrong Size/Color"
    ]

    for i, row in returns_sales.iterrows():
        original_order_date = row['OrderDate']
        # Ensure return date is after order date, but within a reasonable window (e.g., 30 days)
        return_date = fake.date_time_between(
            start_date=original_order_date,
            end_date=original_order_date + timedelta(days=30)
        )
        # Ensure return quantity is less than or equal to original quantity
        return_quantity = random.randint(1, row['Quantity'])
        refund_amount = round(return_quantity * row['UnitPrice'], 2)

        returns_data.append({
            "ReturnID": 200000 + i,
            "SaleID": row['SaleID'],
            "ReturnDate": return_date,
            "CustomerID": row['CustomerID'],
            "ProductID": row['ProductID'],
            "ReturnQuantity": return_quantity,
            "ReturnReason": random.choice(return_reasons),
            "RefundAmount": refund_amount
        })

    df = pd.DataFrame(returns_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully generated {len(df)} rows of returns data in '{OUTPUT_CSV}'.")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_returns_data()
