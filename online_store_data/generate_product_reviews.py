
import csv
from faker import Faker
import random

fake = Faker()

def generate_product_reviews(num_reviews=100):
    reviews = []
    for i in range(1, num_reviews + 1):
        reviews.append({
            "ReviewID": i,
            "ProductID": random.randint(1, 100),  # Assuming 100 products
            "CustomerID": random.randint(1, 100), # Assuming 100 customers
            "Rating": random.randint(1, 5),
            "Comment": fake.paragraph(nb_sentences=2),
            "ReviewDate": fake.date_this_year()
        })
    return reviews

def write_to_csv(reviews):
    with open('product_reviews.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ReviewID", "ProductID", "CustomerID", "Rating", "Comment", "ReviewDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for review in reviews:
            writer.writerow(review)

if __name__ == "__main__":
    reviews_data = generate_product_reviews()
    write_to_csv(reviews_data)
    print("Generated product_reviews.csv with 100 records.")
