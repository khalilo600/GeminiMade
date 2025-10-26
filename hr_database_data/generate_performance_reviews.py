
import csv
from faker import Faker
import random

fake = Faker()

def generate_performance_reviews(num_reviews=100):
    reviews = []
    ratings = [1, 2, 3, 4, 5] # 1-5 scale
    for i in range(1, num_reviews + 1):
        reviews.append({
            "ReviewID": i,
            "EmployeeID": random.randint(1, 100),  # Assuming 100 employees
            "ReviewDate": fake.date_this_year(),
            "ReviewerID": random.randint(1, 100),  # Assuming reviewers are also employees
            "Rating": random.choice(ratings),
            "Comments": fake.paragraph()
        })
    return reviews

def write_to_csv(reviews):
    with open('performance_reviews.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ReviewID", "EmployeeID", "ReviewDate", "ReviewerID", "Rating", "Comments"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for review in reviews:
            writer.writerow(review)

if __name__ == "__main__":
    reviews_data = generate_performance_reviews()
    write_to_csv(reviews_data)
    print("Generated performance_reviews.csv with 100 records.")
