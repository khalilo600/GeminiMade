
import csv
import random

def generate_movie_genres(num_records=100):
    movie_genres = []
    for i in range(1, num_records + 1):
        movie_genres.append({
            "MovieGenreID": i,
            "MovieID": random.randint(1, 50),  # Assuming 50 movies
            "GenreID": random.randint(1, 10)   # Assuming 10 genres
        })
    return movie_genres

def write_to_csv(movie_genres):
    with open('movie_genres.csv', mode='w', newline='') as csv_file:
        fieldnames = ["MovieGenreID", "MovieID", "GenreID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in movie_genres:
            writer.writerow(record)

if __name__ == "__main__":
    movie_genres_data = generate_movie_genres()
    write_to_csv(movie_genres_data)
    print("Generated movie_genres.csv with 100 records.")
