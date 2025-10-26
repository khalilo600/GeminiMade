
import csv
from faker import Faker
import random
from datetime import timedelta

fake = Faker()

def generate_shipping(num_shipping_records=100):
    shipping_records = []
    statuses = ["Pending", "Shipped", "In Transit", "Delivered", "Failed"]
    for i in range(1, num_shipping_records + 1):
        shipping_date = fake.date_time_this_year()
        delivery_date = shipping_date + timedelta(days=random.randint(1, 10))
        shipping_records.append({
            "ShippingID": i,
            "OrderID": i,  # Assuming one shipping record per order
            "ShippingAddress": fake.address(),
            "ShippingDate": shipping_date,
            "DeliveryDate": delivery_date,
            "Status": random.choice(statuses)
        })
    return shipping_records

def write_to_csv(shipping_records):
    with open('shipping.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ShippingID", "OrderID", "ShippingAddress", "ShippingDate", "DeliveryDate", "Status"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in shipping_records:
            writer.writerow(record)

if __name__ == "__main__":
    shipping_data = generate_shipping()
    write_to_csv(shipping_data)
    print("Generated shipping.csv with 100 records.")
