
import csv
from faker import Faker
import random

fake = Faker()

def generate_movies(num_movies=50):
    movies = []
    for i in range(1, num_movies + 1):
        movies.append({
            "MovieID": i,
            "Title": fake.catch_phrase() + " The Movie",
            "ReleaseYear": random.randint(1980, 2023),
            "DurationMinutes": random.randint(90, 180),
            "Synopsis": fake.paragraph(nb_sentences=3),
            "DirectorID": random.randint(1, 20)  # Assuming 20 directors
        })
    return movies

def write_to_csv(movies):
    with open('movies.csv', mode='w', newline='') as csv_file:
        fieldnames = ["MovieID", "Title", "ReleaseYear", "DurationMinutes", "Synopsis", "DirectorID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for movie in movies:
            writer.writerow(movie)

if __name__ == "__main__":
    movies_data = generate_movies()
    write_to_csv(movies_data)
    print("Generated movies.csv with 50 records.")
