
import csv
from faker import Faker
import random

fake = Faker()

def generate_tracks(num_tracks=500):
    tracks = []
    for i in range(1, num_tracks + 1):
        tracks.append({
            "TrackID": i,
            "Title": fake.sentence(nb_words=4),
            "AlbumID": random.randint(1, 100),  # Assuming 100 albums
            "ArtistID": random.randint(1, 50),   # Assuming 50 artists
            "DurationSeconds": random.randint(120, 480),
            "TrackNumber": random.randint(1, 15)
        })
    return tracks

def write_to_csv(tracks):
    with open('tracks.csv', mode='w', newline='') as csv_file:
        fieldnames = ["TrackID", "Title", "AlbumID", "ArtistID", "DurationSeconds", "TrackNumber"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for track in tracks:
            writer.writerow(track)

if __name__ == "__main__":
    tracks_data = generate_tracks()
    write_to_csv(tracks_data)
    print("Generated tracks.csv with 500 records.")
