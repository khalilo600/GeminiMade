
import csv
from faker import Faker
import random

fake = Faker()

def generate_registrations(num_registrations=150):
    registrations = []
    for i in range(1, num_registrations + 1):
        registrations.append({
            "RegistrationID": i,
            "EventID": random.randint(1, 20),  # Assuming 20 events
            "AttendeeID": random.randint(1, 100), # Assuming 100 attendees
            "RegistrationDate": fake.date_this_year()
        })
    return registrations

def write_to_csv(registrations):
    with open('registrations.csv', mode='w', newline='') as csv_file:
        fieldnames = ["RegistrationID", "EventID", "AttendeeID", "RegistrationDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for registration in registrations:
            writer.writerow(registration)

if __name__ == "__main__":
    registrations_data = generate_registrations()
    write_to_csv(registrations_data)
    print("Generated registrations.csv with 150 records.")
