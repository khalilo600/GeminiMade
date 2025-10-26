
import csv
from faker import Faker
import random

fake = Faker()

def generate_orders(num_orders=100):
    orders = []
    statuses = ["Pending", "Processing", "Shipped", "Delivered", "Cancelled"]
    for i in range(1, num_orders + 1):
        orders.append({
            "OrderID": i,
            "CustomerID": random.randint(1, 100),  # Assuming 100 customers
            "OrderDate": fake.date_time_this_year(),
            "TotalAmount": round(random.uniform(10, 1000), 2),
            "Status": random.choice(statuses)
        })
    return orders

def write_to_csv(orders):
    with open('orders.csv', mode='w', newline='') as csv_file:
        fieldnames = ["OrderID", "CustomerID", "OrderDate", "TotalAmount", "Status"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for order in orders:
            writer.writerow(order)

if __name__ == "__main__":
    orders_data = generate_orders()
    write_to_csv(orders_data)
    print("Generated orders.csv with 100 records.")
