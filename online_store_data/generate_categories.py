
import csv
from faker import Faker

fake = Faker()

def generate_categories(num_categories=10):
    categories = []
    category_names = [
        "Electronics", "Books", "Clothing", "Home & Kitchen", "Sports & Outdoors",
        "Toys & Games", "Beauty & Personal Care", "Automotive", "Health & Household", "Pet Supplies"
    ]
    for i in range(1, num_categories + 1):
        categories.append({
            "CategoryID": i,
            "CategoryName": category_names[i-1]
        })
    return categories

def write_to_csv(categories):
    with open('categories.csv', mode='w', newline='') as csv_file:
        fieldnames = ["CategoryID", "CategoryName"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for category in categories:
            writer.writerow(category)

if __name__ == "__main__":
    categories_data = generate_categories()
    write_to_csv(categories_data)
    print("Generated categories.csv with 10 records.")
