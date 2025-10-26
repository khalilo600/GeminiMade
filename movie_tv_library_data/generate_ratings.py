
import csv
from faker import Faker
import random

fake = Faker()

def generate_ratings(num_ratings=100):
    ratings = []
    for i in range(1, num_ratings + 1):
        movie_id = random.randint(1, 50) if random.random() > 0.5 else None
        tv_show_id = random.randint(1, 30) if movie_id is None else None

        ratings.append({
            "RatingID": i,
            "UserID": random.randint(1, 20),  # Assuming 20 users
            "MovieID": movie_id,
            "TVShowID": tv_show_id,
            "Rating": random.randint(1, 5),
            "RatingDate": fake.date_this_year()
        })
    return ratings

def write_to_csv(ratings):
    with open('ratings.csv', mode='w', newline='') as csv_file:
        fieldnames = ["RatingID", "UserID", "MovieID", "TVShowID", "Rating", "RatingDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for rating in ratings:
            writer.writerow(rating)

if __name__ == "__main__":
    ratings_data = generate_ratings()
    write_to_csv(ratings_data)
    print("Generated ratings.csv with 100 records.")
