
import csv
from faker import Faker
import random

fake = Faker()

def generate_albums(num_albums=100):
    albums = []
    for i in range(1, num_albums + 1):
        albums.append({
            "AlbumID": i,
            "Title": fake.catch_phrase() + " Album",
            "ArtistID": random.randint(1, 50),  # Assuming 50 artists
            "ReleaseYear": random.randint(1980, 2023),
            "GenreID": random.randint(1, 10)   # Assuming 10 genres
        })
    return albums

def write_to_csv(albums):
    with open('albums.csv', mode='w', newline='') as csv_file:
        fieldnames = ["AlbumID", "Title", "ArtistID", "ReleaseYear", "GenreID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for album in albums:
            writer.writerow(album)

if __name__ == "__main__":
    albums_data = generate_albums()
    write_to_csv(albums_data)
    print("Generated albums.csv with 100 records.")
