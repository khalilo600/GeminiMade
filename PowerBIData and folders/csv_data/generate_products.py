
import pandas as pd
from faker import Faker
import random

# --- Configuration ---
NUM_PRODUCTS = 100  # Number of unique products to generate
OUTPUT_CSV = "csv_data/products.csv"

fake = Faker()

products_data = {
    "Electronics": ["Laptop", "Smartphone", "Tablet", "Headphones", "Monitor", "Camera", "Smartwatch", "Drone"],
    "Books": ["Science Fiction Novel", "History Book", "Cookbook", "Biography", "Fantasy Novel", "Thriller", "Self-Help Book"],
    "Home Goods": ["Coffee Maker", "Blender", "Toaster", "Vacuum Cleaner", "Dinnerware Set", "Air Fryer", "Robot Vacuum"],
    "Apparel": ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Dress Shirt", "Hoodie", "Socks"],
    "Sports": ["Basketball", "Yoga Mat", "Dumbbells", "Running Shoes", "Tent", "Bicycle", "Football"],
    "Groceries": ["Milk", "Bread", "Eggs", "Cheese", "Apples", "Bananas", "Coffee", "Tea"]
}

suppliers = [fake.company() for _ in range(20)]

def generate_products():
    """Generates a products dimension table."""
    print(f"Generating {NUM_PRODUCTS} unique products...")
    
    product_list = []
    product_id = 1
    
    # Ensure a good mix of products from categories
    for category, items in products_data.items():
        for item in items:
            if product_id <= NUM_PRODUCTS:
                product_list.append({
                    "ProductID": product_id,
                    "ProductName": item,
                    "Category": category,
                    "Supplier": random.choice(suppliers)
                })
                product_id += 1
            else:
                break
        if product_id > NUM_PRODUCTS:
            break

    # If we still need more products, generate generic ones
    while product_id <= NUM_PRODUCTS:
        category = random.choice(list(products_data.keys()))
        product_name = fake.word().capitalize() + " " + fake.word().capitalize()
        product_list.append({
            "ProductID": product_id,
            "ProductName": product_name,
            "Category": category,
            "Supplier": random.choice(suppliers)
        })
        product_id += 1

    df = pd.DataFrame(product_list)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved products table to {OUTPUT_CSV}")
    print(df.head())

if __name__ == "__main__":
    generate_products()
