
import csv
from faker import Faker
import random

fake = Faker()

def generate_playlists(num_playlists=40):
    playlists = []
    for i in range(1, num_playlists + 1):
        playlists.append({
            "PlaylistID": i,
            "UserID": random.randint(1, 20),  # Assuming 20 users
            "PlaylistName": fake.word().capitalize() + " Mix",
            "CreatedAt": fake.date_time_this_year()
        })
    return playlists

def write_to_csv(playlists):
    with open('playlists.csv', mode='w', newline='') as csv_file:
        fieldnames = ["PlaylistID", "UserID", "PlaylistName", "CreatedAt"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for playlist in playlists:
            writer.writerow(playlist)

if __name__ == "__main__":
    playlists_data = generate_playlists()
    write_to_csv(playlists_data)
    print("Generated playlists.csv with 40 records.")
