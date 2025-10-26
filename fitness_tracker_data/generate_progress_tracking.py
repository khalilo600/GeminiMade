
import csv
from faker import Faker
import random

fake = Faker()

def generate_progress_tracking(num_records=100):
    progress_records = []
    for i in range(1, num_records + 1):
        progress_records.append({
            "ProgressID": i,
            "UserID": random.randint(1, 20),  # Assuming 20 users
            "TrackingDate": fake.date_this_year(),
            "WeightKg": round(random.uniform(50, 120), 1),
            "BodyFatPercentage": round(random.uniform(10, 35), 1),
            "Notes": fake.sentence() if random.random() > 0.7 else "" # Optional notes
        })
    return progress_records

def write_to_csv(progress_records):
    with open('progress_tracking.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ProgressID", "UserID", "TrackingDate", "WeightKg", "BodyFatPercentage", "Notes"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in progress_records:
            writer.writerow(record)

if __name__ == "__main__":
    progress_data = generate_progress_tracking()
    write_to_csv(progress_data)
    print("Generated progress_tracking.csv with 100 records.")
