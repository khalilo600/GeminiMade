
import csv
from faker import Faker
import random

fake = Faker()

def generate_events(num_events=20):
    events = []
    statuses = ["Planned", "Active", "Completed", "Cancelled"]
    for i in range(1, num_events + 1):
        start_date = fake.date_this_year()
        end_date = fake.date_between(start_date=start_date, end_date="+6M")
        events.append({
            "EventID": i,
            "EventName": fake.catch_phrase() + " Conference",
            "Description": fake.paragraph(),
            "StartDate": start_date,
            "EndDate": end_date,
            "VenueID": random.randint(1, 5),  # Assuming 5 venues
            "Status": random.choice(statuses)
        })
    return events

def write_to_csv(events):
    with open('events.csv', mode='w', newline='') as csv_file:
        fieldnames = ["EventID", "EventName", "Description", "StartDate", "EndDate", "VenueID", "Status"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for event in events:
            writer.writerow(event)

if __name__ == "__main__":
    events_data = generate_events()
    write_to_csv(events_data)
    print("Generated events.csv with 20 records.")
