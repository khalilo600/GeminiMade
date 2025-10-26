
import csv
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

def generate_projects(num_records=50):
    projects = []
    for i in range(1, num_records + 1):
        start_date = fake.date_between(start_date='-2y', end_date='today')
        end_date = start_date + timedelta(days=random.randint(30, 365))
        projects.append({
            "ProjectID": i,
            "ProjectName": fake.catch_phrase() + " Project",
            "StartDate": start_date.strftime('%Y-%m-%d'),
            "EndDate": end_date.strftime('%Y-%m-%d'),
            "Budget": round(random.uniform(10000, 500000), 2)
        })
    return projects

def write_to_csv(data):
    with open('projects.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ProjectID", "ProjectName", "StartDate", "EndDate", "Budget"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in data:
            writer.writerow(record)

if __name__ == "__main__":
    projects_data = generate_projects()
    write_to_csv(projects_data)
    print("Generated projects.csv with 50 records.")
