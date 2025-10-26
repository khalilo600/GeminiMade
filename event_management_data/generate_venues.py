
import csv
from faker import Faker

fake = Faker()

def generate_venues(num_venues=5):
    venues = []
    for i in range(1, num_venues + 1):
        venues.append({
            "VenueID": i,
            "VenueName": fake.company() + " Convention Center",
            "Address": fake.address(),
            "Capacity": fake.random_int(min=100, max=5000)
        })
    return venues

def write_to_csv(venues):
    with open('venues.csv', mode='w', newline='') as csv_file:
        fieldnames = ["VenueID", "VenueName", "Address", "Capacity"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for venue in venues:
            writer.writerow(venue)

if __name__ == "__main__":
    venues_data = generate_venues()
    write_to_csv(venues_data)
    print("Generated venues.csv with 5 records.")
