
import csv
from faker import Faker
import random

fake = Faker()

def generate_wishlists(num_wishlists=100):
    wishlists = []
    for i in range(1, num_wishlists + 1):
        wishlists.append({
            "WishlistID": i,
            "CustomerID": random.randint(1, 100),  # Assuming 100 customers
            "ProductID": random.randint(1, 100),   # Assuming 100 products
            "AddedDate": fake.date_this_year()
        })
    return wishlists

def write_to_csv(wishlists):
    with open('wishlists.csv', mode='w', newline='') as csv_file:
        fieldnames = ["WishlistID", "CustomerID", "ProductID", "AddedDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for wishlist in wishlists:
            writer.writerow(wishlist)

if __name__ == "__main__":
    wishlists_data = generate_wishlists()
    write_to_csv(wishlists_data)
    print("Generated wishlists.csv with 100 records.")
