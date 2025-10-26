
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

# Initialize Faker
fake = Faker()

# Number of rows
num_rows = 10000

# --- Create Products Table ---
def create_products_data(n):
    products = []
    for _ in range(n):
        products.append({
            "ProductID": _ + 1,
            "ProductName": fake.word(),
            "Category": random.choice(["Electronics", "Books", "Clothing", "Home Goods", "Toys"]),
            "Price": round(random.uniform(10, 500), 2),
            "Cost": round(random.uniform(5, 450), 2)
        })
    return pd.DataFrame(products)

# --- Create Customers Table ---
def create_customers_data(n):
    customers = []
    for _ in range(n):
        customers.append({
            "CustomerID": _ + 1,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Email": fake.email(),
            "City": fake.city(),
            "Country": fake.country(),
            "Latitude": float(fake.latitude()),
            "Longitude": float(fake.longitude()),
            "IsLoyaltyMember": random.choice([True, False])
        })
    return pd.DataFrame(customers)

# --- Create Dates Table ---
def create_dates_data(n):
    dates = []
    start_date = datetime(2022, 1, 1)
    for i in range(n):
        date = start_date + timedelta(days=i)
        dates.append({
            "DateID": i + 1,
            "Date": date,
            "Year": date.year,
            "Quarter": (date.month - 1) // 3 + 1,
            "Month": date.month,
            "Day": date.day,
            "Weekday": date.strftime("%A")
        })
    return pd.DataFrame(dates)

# --- Create Sales Fact Table ---
def create_sales_data(n, num_products, num_customers, num_dates):
    sales = []
    for _ in range(n):
        hour = random.randint(0, 23)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        sales.append({
            "SalesID": _ + 1,
            "ProductID": random.randint(1, num_products),
            "CustomerID": random.randint(1, num_customers),
            "DateID": random.randint(1, num_dates),
            "Quantity": random.randint(1, 10),
            "Discount": round(random.uniform(0, 0.3), 2),
            "Hour": hour,
            "Minute": minute,
            "Second": second,
            "Time": f"{hour:02d}:{minute:02d}:{second:02d}"
        })
    return pd.DataFrame(sales)

# --- Generate and Save Data ---
if __name__ == "__main__":
    products_df = create_products_data(num_rows)
    customers_df = create_customers_data(num_rows)
    dates_df = create_dates_data(num_rows)
    sales_df = create_sales_data(num_rows, num_rows, num_rows, num_rows)

    # Add TotalSale to sales_df
    sales_df = sales_df.merge(products_df[["ProductID", "Price", "Cost"]], on="ProductID")
    sales_df["TotalSale"] = sales_df["Quantity"] * sales_df["Price"] * (1 - sales_df["Discount"])
    sales_df["TotalCost"] = sales_df["Quantity"] * sales_df["Cost"]
    sales_df["Profit"] = sales_df["TotalSale"] - sales_df["TotalCost"]
    sales_df = sales_df.drop(columns=["Price", "Cost"])

    # Save to CSV
    products_df.to_csv("Products.csv", index=False)
    customers_df.to_csv("Customers.csv", index=False)
    dates_df.to_csv("Dates.csv", index=False)
    sales_df.to_csv("Sales.csv", index=False)

    print(f"Generated {num_rows} rows for each table and saved to CSV files.")

