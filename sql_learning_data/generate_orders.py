
import csv
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

def generate_orders(num_records=100):
    orders = []
    for i in range(1, num_records + 1):
        order_date = fake.date_between(start_date='-1y', end_date='today')
        orders.append({
            "OrderID": i,
            "CustomerID": random.randint(1, 50), # Assuming 50 customers
            "OrderDate": order_date.strftime('%Y-%m-%d'),
            "TotalAmount": round(random.uniform(20, 500), 2)
        })
    return orders

def write_to_csv(data):
    with open('orders.csv', mode='w', newline='') as csv_file:
        fieldnames = ["OrderID", "CustomerID", "OrderDate", "TotalAmount"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in data:
            writer.writerow(record)

if __name__ == "__main__":
    orders_data = generate_orders()
    write_to_csv(orders_data)
    print("Generated orders.csv with 100 records.")
