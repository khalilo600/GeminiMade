
import csv
from faker import Faker
import random

fake = Faker()

def generate_products(num_products=20):
    products = []
    for i in range(1, num_products + 1):
        products.append({
            "ProductID": i,
            "ProductName": fake.catch_phrase(),
            "Price": round(random.uniform(50, 5000), 2)
        })
    return products

def write_to_csv(products):
    with open('products.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ProductID", "ProductName", "Price"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for product in products:
            writer.writerow(product)

if __name__ == "__main__":
    products_data = generate_products()
    write_to_csv(products_data)
    print("Generated products.csv with 20 records.")
