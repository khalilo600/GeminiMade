
import csv
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

def generate_sales_data(num_records=1000):
    sales_data = []
    regions = ["North", "South", "East", "West"]
    product_categories = ["Electronics", "Clothing", "Home Goods", "Books"]

    for i in range(1, num_records + 1):
        sale_date = fake.date_between(start_date='-2y', end_date='today')
        sales_data.append({
            "SaleID": i,
            "Date": sale_date.strftime('%Y-%m-%d'),
            "Region": random.choice(regions),
            "ProductCategory": random.choice(product_categories),
            "Q1_Sales": round(random.uniform(100, 10000), 2),
            "Q2_Sales": round(random.uniform(100, 10000), 2),
            "Q3_Sales": round(random.uniform(100, 10000), 2),
            "Q4_Sales": round(random.uniform(100, 10000), 2)
        })
    return sales_data

def write_to_csv(data):
    with open('sales_data.csv', mode='w', newline='') as csv_file:
        fieldnames = ["SaleID", "Date", "Region", "ProductCategory", "Q1_Sales", "Q2_Sales", "Q3_Sales", "Q4_Sales"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in data:
            writer.writerow(record)

if __name__ == "__main__":
    sales_data = generate_sales_data(num_records=1000)
    write_to_csv(sales_data)
    print("Generated sales_data.csv with 1000 records.")
