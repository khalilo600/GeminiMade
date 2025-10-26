
import csv
from faker import Faker

fake = Faker()

def generate_artists(num_artists=50):
    artists = []
    for i in range(1, num_artists + 1):
        artists.append({
            "ArtistID": i,
            "ArtistName": fake.name(),
            "Bio": fake.paragraph(nb_sentences=2)
        })
    return artists

def write_to_csv(artists):
    with open('artists.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ArtistID", "ArtistName", "Bio"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for artist in artists:
            writer.writerow(artist)

if __name__ == "__main__":
    artists_data = generate_artists()
    write_to_csv(artists_data)
    print("Generated artists.csv with 50 records.")
