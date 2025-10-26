
import csv
from faker import Faker

fake = Faker()

def generate_attendees(num_attendees=100):
    attendees = []
    for i in range(1, num_attendees + 1):
        attendees.append({
            "AttendeeID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Email": fake.email(),
            "Company": fake.company()
        })
    return attendees

def write_to_csv(attendees):
    with open('attendees.csv', mode='w', newline='') as csv_file:
        fieldnames = ["AttendeeID", "FirstName", "LastName", "Email", "Company"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for attendee in attendees:
            writer.writerow(attendee)

if __name__ == "__main__":
    attendees_data = generate_attendees()
    write_to_csv(attendees_data)
    print("Generated attendees.csv with 100 records.")
