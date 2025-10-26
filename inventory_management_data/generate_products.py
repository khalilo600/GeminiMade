
import csv
from faker import Faker
import random

fake = Faker()

def generate_products(num_products=50):
    products = []
    for i in range(1, num_products + 1):
        products.append({
            "ProductID": i,
            "ProductName": fake.catch_phrase(),
            "Description": fake.text(),
            "Price": round(random.uniform(10, 500), 2),
            "SupplierID": random.randint(1, 10)  # Assuming 10 suppliers
        })
    return products

def write_to_csv(products):
    with open('products.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ProductID", "ProductName", "Description", "Price", "SupplierID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for product in products:
            writer.writerow(product)

if __name__ == "__main__":
    products_data = generate_products()
    write_to_csv(products_data)
    print("Generated products.csv with 50 records.")
