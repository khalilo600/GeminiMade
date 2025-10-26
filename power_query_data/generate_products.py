
import csv
from faker import Faker
import random

fake = Faker()

def generate_products(num_records=1000):
    products = []
    categories = ["Electronics", "Clothing", "Home Goods", "Books", "Food", "Toys"]
    for i in range(1, num_records + 1):
        products.append({
            "ProductID": i,
            "ProductName": fake.word().capitalize() + " " + fake.color_name() + " " + str(i),
            "Category": random.choice(categories),
            "UnitPrice": round(random.uniform(5, 500), 2),
            "StockLevel": random.randint(0, 200)
        })
    return products

def write_to_csv(data):
    with open('products.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ProductID", "ProductName", "Category", "UnitPrice", "StockLevel"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in data:
            writer.writerow(record)

if __name__ == "__main__":
    products_data = generate_products(num_records=1000)
    write_to_csv(products_data)
    print("Generated products.csv with 1000 records.")
