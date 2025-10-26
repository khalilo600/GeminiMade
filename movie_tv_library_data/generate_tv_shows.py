
import csv
from faker import Faker
import random

fake = Faker()

def generate_tv_shows(num_tv_shows=30):
    tv_shows = []
    for i in range(1, num_tv_shows + 1):
        start_year = random.randint(1990, 2020)
        end_year = start_year + random.randint(0, 5) if random.random() > 0.3 else None # Some shows are ongoing
        tv_shows.append({
            "TVShowID": i,
            "Title": fake.catch_phrase() + " The Series",
            "StartYear": start_year,
            "EndYear": end_year,
            "Synopsis": fake.paragraph(nb_sentences=3),
            "CreatorDirectorID": random.randint(1, 20) # Assuming 20 directors/creators
        })
    return tv_shows

def write_to_csv(tv_shows):
    with open('tv_shows.csv', mode='w', newline='') as csv_file:
        fieldnames = ["TVShowID", "Title", "StartYear", "EndYear", "Synopsis", "CreatorDirectorID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for show in tv_shows:
            writer.writerow(show)

if __name__ == "__main__":
    tv_shows_data = generate_tv_shows()
    write_to_csv(tv_shows_data)
    print("Generated tv_shows.csv with 30 records.")
