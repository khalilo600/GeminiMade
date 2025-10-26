
import csv
from faker import Faker
import random

fake = Faker()

def generate_products(num_products=100):
    products = []
    for i in range(1, num_products + 1):
        products.append({
            "ProductID": i,
            "ProductName": fake.catch_phrase(),
            "Description": fake.text(),
            "Price": round(random.uniform(5, 1000), 2),
            "CategoryID": random.randint(1, 10)  # Assuming 10 categories
        })
    return products

def write_to_csv(products):
    with open('products.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ProductID", "ProductName", "Description", "Price", "CategoryID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for product in products:
            writer.writerow(product)

if __name__ == "__main__":
    products_data = generate_products()
    write_to_csv(products_data)
    print("Generated products.csv with 100 records.")
